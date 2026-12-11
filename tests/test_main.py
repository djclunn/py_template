from pathlib import Path

from py_template.main import main

def test_main_file_logger(tmp_path):
    path = Path(tmp_path) / "test.log"
    path_str = path.as_posix()
    args = ["-m", "ARRRRG", "--log-file", path_str]
    assert path.exists() == False
    main(args)
    assert path.exists() == True

    