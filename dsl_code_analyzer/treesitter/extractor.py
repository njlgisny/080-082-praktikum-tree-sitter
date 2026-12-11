
def get_parameters(function_node):
    parameters = function_node.child_by_field_name("parameters")
    parameter_info = []

    if parameters is None:
        return parameter_info

    for parameter in parameters.named_children:
        if parameter.type == "identifier":
            parameter_info.append({
                "name": parameter.text.decode("utf-8"),
                "type": None
            })

        elif parameter.type in [
            "typed_parameter",
            "typed_default_parameter",
            "default_parameter"
        ]:
            name = parameter.child_by_field_name("name")
            type_node = parameter.child_by_field_name("type")

            if name is None and parameter.named_children:
                name = parameter.named_children[0]

            if name:
                parameter_info.append({
                    "name": name.text.decode("utf-8"),
                    "type": type_node.text.decode("utf-8") if type_node else None
                })

        elif parameter.type in [
            "list_splat_pattern",
            "dictionary_splat_pattern"
        ]:
            prefix = "*" if parameter.type == "list_splat_pattern" else "**"

            parameter_info.append({
                "name": prefix + parameter.named_children[0].text.decode("utf-8"),
                "type": None
            })

    return parameter_info


def get_operators(function_node):
    operators = []

    def traverse(node):
        if node.type == "binary_operator":
            operator = node.child_by_field_name("operator")

            if operator:
                operators.append(operator.text.decode("utf-8"))

        for child in node.children:
            traverse(child)

    traverse(function_node)
    return operators


def get_assignments(function_node):
    assignments = []

    def traverse(node):
        if node.type == "assignment":
            left = node.child_by_field_name("left")

            if left:
                assignments.append(left.text.decode("utf-8"))

        for child in node.children:
            traverse(child)

    traverse(function_node)
    return assignments


def get_returns(function_node):
    returns = []

    def traverse(node):
        if node.type == "return_statement":
            return_value = None

            if node.named_children:
                return_value = node.named_children[0].text.decode("utf-8")

            returns.append({
                "expression": return_value,
                "line": node.start_point[0] + 1
            })

        for child in node.children:
            traverse(child)

    traverse(function_node)
    return returns


def get_function_calls(function_node):
    calls = []

    def traverse(node):
        if node.type == "call":
            function = node.child_by_field_name("function")
            arguments = node.child_by_field_name("arguments")

            argument_list = []

            if arguments:
                for argument in arguments.named_children:
                    argument_list.append(argument.text.decode("utf-8"))

            calls.append({
                "name": function.text.decode("utf-8") if function else None,
                "arguments": argument_list,
                "line": node.start_point[0] + 1
            })

        for child in node.children:
            traverse(child)

    traverse(function_node)
    return calls


def get_function_info(function_node):
    return_node = function_node.child_by_field_name("return_type")
    parameters = get_parameters(function_node)
    name_node = function_node.child_by_field_name("name")

    # self tidak dihitung sebagai parameter method
    if parameters and parameters[0]["name"] == "self":
        parameters = parameters[1:]

    return {
        "name": name_node.text.decode("utf-8"),
        "line": function_node.start_point[0] + 1,
        "parameters": parameters,
        "parameter_count": len(parameters),
        "return_type": return_node.text.decode("utf-8") if return_node else None,
        "operators": get_operators(function_node),
        "assignments": get_assignments(function_node),
        "returns": get_returns(function_node),
        "function_calls": get_function_calls(function_node)
    }


def extract_info(tree):
    root = tree.root_node

    classes = []
    functions = {}

    for node in root.named_children:
        if node.type == "class_definition":
            class_name = node.child_by_field_name("name").text.decode("utf-8")
            classes.append(class_name)

            body = node.child_by_field_name("body")

            if body:
                for child in body.named_children:
                    if child.type == "function_definition":
                        info = get_function_info(child)
                        functions[class_name + "." + info["name"]] = info

        elif node.type == "function_definition":
            info = get_function_info(node)
            functions[info["name"]] = info

    return {
        "classes": classes,
        "functions": functions
    }
