
from pathlib import Path

from dsl_code_analyzer.treesitter.parser import parse_source
from dsl_code_analyzer.treesitter.extractor import extract_info
from dsl_code_analyzer.dsl.interpreter import interpret
from dsl_code_analyzer.evaluator.evaluator import evaluate_rules


BASE_DIR = Path(__file__).parent


def main():
    # 1. Membaca source Python
    source_path = BASE_DIR / "source" / "student_code.py"
    source = source_path.read_text(encoding="utf-8")

    # 2. Parsing Python menggunakan Tree-sitter
    tree = parse_source(source)

    # 3. Mengekstraksi informasi program
    program_info = extract_info(tree)

    # 4. Membaca file DSL
    dsl_path = BASE_DIR / "rules" / "assignment.dsl"
    dsl_code = dsl_path.read_text(encoding="utf-8")

    # 5. Menginterpretasikan aturan DSL
    rules = interpret(dsl_code)

    # 6. Mengevaluasi aturan terhadap source Python
    results = evaluate_rules(rules, program_info)

    # 7. Menampilkan dan menyimpan hasil evaluasi
    report_path = BASE_DIR / "reports" / "result.txt"
    report_path.parent.mkdir(parents=True, exist_ok=True)

    with report_path.open("w", encoding="utf-8") as file:
        for result in results:
            line = str(result)
            print(line)
            file.write(line + "\n")

    print(f"\nLaporan berhasil disimpan di: {report_path}")


if __name__ == "__main__":
    main()
