# main.py - pipeline orchestrator

source = read_source("source/student_code.py")

# 1. Parse Python
cst = parse_source(source)

# 2. Extract information
program_info = extract_info(cst, source)

# 3. Read and parse DSL
dsl_code = read_rules("rules/assignment.dsl")
dsl_tree = parse_dsl(dsl_code)

# 4. Interpret and evaluate
rules = execute_rules(dsl_tree)
results = evaluate_rules(rules, program_info)

# 5. Generate report
generate_report(results)