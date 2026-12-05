from pathlib import Path
from lark import Lark


GRAMMAR_PATH = Path(__file__).parent / "grammar.lark"


def create_parser():
    return Lark.open(
        str(GRAMMAR_PATH),
        parser="lalr"
    )


def parse_dsl(dsl_code):
    parser = create_parser()
    return parser.parse(dsl_code)


if __name__ == "__main__":
    dsl_path = Path(__file__).parent.parent / "rules" / "assignment.dsl"
    dsl_code = dsl_path.read_text(encoding="utf-8")

    try:
        tree = parse_dsl(dsl_code)

        print("DSL berhasil diparsing!")
        print("\nParse Tree:")
        print(tree.pretty())

    except Exception as error:
        print("Terjadi kesalahan saat parsing:")
        print(error)
