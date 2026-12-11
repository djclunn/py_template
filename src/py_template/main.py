import logging

from py_template.data_model import Entry
from py_template.cli import cli_get_args


logger = logging.getLogger(__name__)

def main(argv: None | list[str] = None) -> int:
    args = cli_get_args(argv)
    return 0
    

if __name__ == "__main__":
    main()
