from tree_sitter import Language, Parser
import tree_sitter_python

PY_LANGUAGE = Language(tree_sitter_python.language())


def parse_source(source_code):
    parser = Parser(PY_LANGUAGE)
    tree = parser.parse(source_code.encode("utf-8"))
    return tree


if __name__ == "__main__":
    from pathlib import Path

    source_path = Path(__file__).resolve().parents[1] / "source" / "student_code.py"
    source_code = source_path.read_text(encoding="utf-8")

    tree = parse_source(source_code)

    print("Hasil parsing:")
    print(tree.root_node)