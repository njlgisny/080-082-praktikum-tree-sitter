def evaluate_rules(rules, source_info):
    results = []

    functions = source_info["functions"]

    for rule in rules:
        function_name = rule["function"]
        function_rules = rule["rules"]

        if function_name not in functions:
            results.append({
                "function": function_name,
                "status": "FAIL",
                "details": ["Function tidak ditemukan"]
            })
            continue

        function_info = functions[function_name]
        details = []

        # Mengecek jumlah parameter
        expected_count = function_rules["parameter_count"]

        if expected_count is not None:
            actual_count = function_info["parameter_count"]

            if actual_count == expected_count:
                details.append("Jumlah parameter sesuai")
            else:
                details.append(
                    f"Jumlah parameter tidak sesuai: "
                    f"expected {expected_count}, found {actual_count}"
                )

        # Mengecek tipe parameter
        expected_types = function_rules["parameter_types"]
        actual_parameters = function_info["parameters"]

        for parameter_name, expected_type in expected_types.items():
            parameter_found = False

            for parameter in actual_parameters:
                if parameter["name"] == parameter_name:
                    parameter_found = True

                    if parameter["type"] == expected_type:
                        details.append(
                            f"Tipe parameter {parameter_name} sesuai"
                        )
                    else:
                        details.append(
                            f"Tipe parameter {parameter_name} tidak sesuai"
                        )

                    break

            if not parameter_found:
                details.append(
                    f"Parameter {parameter_name} tidak ditemukan"
                )

        # Mengecek operator
        expected_operators = function_rules["operators"]
        actual_operators = function_info["operators"]

        for operator in expected_operators:
            if operator in actual_operators:
                details.append(f"Operator {operator} ditemukan")
            else:
                details.append(f"Operator {operator} tidak ditemukan")

        # Mengecek keberadaan return
        if function_rules["require_return"]:
            if function_info["returns"]:
                details.append("Return ditemukan")
            else:
                details.append("Return tidak ditemukan")

        # Mengecek tipe return
        expected_return_type = function_rules["return_type"]

        if expected_return_type is not None:
            actual_return_type = function_info["return_type"]

            if actual_return_type == expected_return_type:
                details.append("Tipe return sesuai")
            else:
                details.append("Tipe return tidak sesuai")

        # Menentukan status evaluasi
        failed = any(
            "tidak sesuai" in detail
            or "tidak ditemukan" in detail
            for detail in details
        )

        results.append({
            "function": function_name,
            "status": "FAIL" if failed else "PASS",
            "details": details
        })

    return results