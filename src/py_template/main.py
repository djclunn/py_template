import logging

from py_template.data_model import Entry
from py_template.cli import cli_get_args
from py_template.logging_config import initialize_logging


logger = logging.getLogger(__name__)

def main(argv: None | list[str] = None) -> int:
    args = cli_get_args(argv)
    initialize_logging(level=args.log_level, log_file=args.log_file)
    logger.info("Got args `%s`", args)
    return 0
    

if __name__ == "__main__":
    args = ["-m", "HELLO"]
    args = ["-m", "ARRRRG", "--log-file", "test.log"]
    main(args)
