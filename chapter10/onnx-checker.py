import sys

def main(arguments):
    help_menu = """
    A command-line tool to quickly verify ONNX models using
    check_model()

    Usage: python onnx-checker.py <model.onnx>
    """

    if "--help" in arguments or "-h" in arguments:
        print(help_menu)
        sys.exit(0)

    if len(arguments) < 2:
        print(help_menu, file=sys.stderr)
        sys.exit(1)

    try:
        with open(arguments[-1], "rb"):
            pass
    except OSError as exc:
        sys.exit(f"Error: cannot read ONNX model file '{arguments[-1]}': {exc.strerror}")

    import onnx

    model = onnx.load(arguments[-1])
    onnx.checker.check_model(model)
    print(onnx.helper.printable_graph(model.graph))


if __name__ == '__main__':
    main(sys.argv)
