import logging

from py_template.data_model import Entry
from py_template.cli import cli_get_args
from py_template.logging_config import initialize_logging


logger = logging.getLogger(__name__)

def main(argv: None | list[str] = None) -> int:
    args = cli_get_args(argv)
    initialize_logging(level=args.log_level)
    return 0
    

if __name__ == "__main__":
    main()
