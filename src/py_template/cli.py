import argparse


def main(argv: None | list[str] = None) -> None:
    """
    Quick sanity test for cli arg parse
    """
    argv = ["-m", "HELLO"]
    args = cli_get_args(argv=argv)
    # can't use logger before parsing CLI args
    # so we use print here
    print(f"Got argument {args.the_arg}")

def cli_get_args(argv: None | list[str] = None):
    parser = argparse.ArgumentParser(description="Find and parse logs into sqlite DB")

    parser.add_argument(
        "--log-file",
        help="Log to file in addition to console"
    )
    parser.add_argument(
        "--log-level",
        default="INFO",
    )
    parser.add_argument(
        "-m",
        "--my-arg",
        dest="the_arg",
        help="Example argument",
        required=True
    )
    return parser.parse_args(argv)

if __name__ == "__main__":
    main()

