
def evaluate_rules(rules, source_info):
    results = []
    functions = source_info["functions"]

    def detect_type(value):
        value = value.strip()

        if (
            (value.startswith('"') and value.endswith('"'))
            or (value.startswith("'") and value.endswith("'"))
        ):
            return "str"

        try:
            number = float(value)

            if "." in value:
                return "float"

            return "int"

        except ValueError:
            return None

    def find_function_by_name(name):
        matches = [
            info
            for key, info in functions.items()
            if key.split(".")[-1] == name
        ]

        if len(matches) == 1:
            return matches[0]

        return None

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

        # Pemeriksaan jumlah parameter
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

        # Pemeriksaan tipe parameter
        for parameter_name, expected_type in (
            function_rules["parameter_types"].items()
        ):
            parameter_found = False

            for parameter in function_info["parameters"]:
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

        # Pemeriksaan operator
        for operator in function_rules["operators"]:
            if operator in function_info["operators"]:
                details.append(f"Operator {operator} ditemukan")
            else:
                details.append(
                    f"Operator {operator} tidak ditemukan"
                )

        # Pemeriksaan return
        if function_rules["require_return"]:
            if function_info["returns"]:
                details.append("Return ditemukan")
            else:
                details.append("Return tidak ditemukan")

        # Pemeriksaan tipe return
        expected_return_type = function_rules["return_type"]

        if expected_return_type is not None:
            if function_info["return_type"] == expected_return_type:
                details.append("Tipe return sesuai")
            else:
                details.append("Tipe return tidak sesuai")

        # Pemeriksaan argumen pada pemanggilan fungsi tertentu
        call_checks = function_rules.get("call_argument_types", [])

        for call_check in call_checks:
            callee_name = call_check["callee"]
            expected_type = call_check["type"]

            target_function = find_function_by_name(callee_name)

            if target_function is None:
                details.append(
                    f"Fungsi tujuan {callee_name} tidak ditemukan "
                    f"atau ambigu"
                )
                continue

            target_parameters = target_function["parameters"]

            # Cari pemanggilan fungsi tujuan dalam fungsi yang diperiksa
            matching_calls = [
                call
                for call in function_info["function_calls"]
                if call["name"].split(".")[-1] == callee_name
            ]

            if not matching_calls:
                details.append(
                    f"Pemanggilan {callee_name} tidak ditemukan"
                )
                continue

            for call in matching_calls:
                if not target_parameters:
                    continue

                # Cek argumen sesuai parameter yang bertipe expected
                for index, parameter in enumerate(target_parameters):
                    if parameter["type"] != expected_type:
                        continue

                    if index >= len(call["arguments"]):
                        details.append(
                            f"Argumen untuk {callee_name} tidak tersedia"
                        )
                        continue

                    argument = call["arguments"][index]
                    actual_type = detect_type(argument)

                    if actual_type is None:
                        details.append(
                            f"Tipe argumen {argument} belum dapat "
                            f"dipastikan"
                        )
                    elif actual_type == expected_type:
                        details.append(
                            f"Argumen {argument} pada {callee_name} sesuai"
                        )
                    else:
                        details.append(
                            f"Argumen {argument} pada {callee_name} "
                            f"tidak sesuai: expected {expected_type}, "
                            f"found {actual_type}"
                        )

        # Status evaluasi
        failed = any(
            "tidak sesuai" in detail
            or "tidak ditemukan" in detail
            or "tidak tersedia" in detail
            or "ambigu" in detail
            for detail in details
        )

        results.append({
            "function": function_name,
            "status": "FAIL" if failed else "PASS",
            "details": details
        })

    return results
