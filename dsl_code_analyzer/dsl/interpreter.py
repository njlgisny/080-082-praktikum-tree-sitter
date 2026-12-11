
from dsl_code_analyzer.dsl.parser import parse_dsl


def interpret(dsl_code):
    tree = parse_dsl(dsl_code)

    interpreted_rules = []

    for statement in tree.children:
        function_name = statement.children[0].value

        rules = {
            "parameter_count": None,
            "parameter_types": {},
            "operators": [],
            "require_return": False,
            "return_type": None,
            "argument_types": [],
            "call_argument_types": []
        }

        for requirement in statement.children[1:]:
            rule_type = requirement.data

            if rule_type == "parameter_count":
                rules["parameter_count"] = int(
                    requirement.children[0].value
                )

            elif rule_type == "parameter_type":
                parameter_name = requirement.children[0].value
                data_type = requirement.children[1].value

                rules["parameter_types"][parameter_name] = data_type

            elif rule_type == "operator_rule":
                operator = requirement.children[0].value
                rules["operators"].append(operator)

            elif rule_type == "return_rule":
                rules["require_return"] = True

            elif rule_type == "return_type":
                rules["require_return"] = True
                rules["return_type"] = requirement.children[0].value

            elif rule_type == "argument_type":
                data_type = requirement.children[0].value

                if data_type not in rules["argument_types"]:
                    rules["argument_types"].append(data_type)

            elif rule_type == "call_argument_type":
                callee_name = requirement.children[0].value
                data_type = requirement.children[1].value

                rules["call_argument_types"].append({
                    "callee": callee_name,
                    "type": data_type
                })

        interpreted_rules.append({
            "function": function_name,
            "rules": rules
        })

    return interpreted_rules


if __name__ == "__main__":
    from pathlib import Path

    dsl_path = (
        Path(__file__).parent.parent
        / "rules"
        / "assignment.dsl"
    )

    dsl_code = dsl_path.read_text(encoding="utf-8")

    result = interpret(dsl_code)

    print("Hasil interpretasi DSL:")

    for item in result:
        print(item)
