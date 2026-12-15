import sys
from pathlib import Path


def main(arguments):
    help_menu = """
    A command-line tool to quickly verify ONNX models using
    check_model()
    Usage: python onnx-checker.py <model.onnx>
    """

    if "--help" in arguments or "-h" in arguments or len(arguments) < 2:
        print(help_menu)
        sys.exit(0)

    target = Path(arguments[-1])
    try:
        is_file = target.is_file()
    except OSError as exc:
        print(f"Error: cannot access ONNX model file: {target}: {exc.strerror}", file=sys.stderr)
        sys.exit(1)
    if not is_file:
        print(f"Error: ONNX model file not found: {target}", file=sys.stderr)
        sys.exit(1)

    import onnx

    model = onnx.load(str(target))
    onnx.checker.check_model(model)
    print(onnx.helper.printable_graph(model.graph))


if __name__ == "__main__":
    main(sys.argv)
