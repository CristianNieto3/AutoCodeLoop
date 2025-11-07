import sys
import os

# Ensure the AutoCodeLoop package directory is on sys.path so imports like
# `from utils.file_utils import ...` work when tests are executed from the repo root.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.file_utils import write, read


def test_write_and_read_creates_file_with_final_newline(tmp_path):
    dest = tmp_path / "subdir" / "example.txt"
    content = "hello world"
    write(dest, content, ensure_final_newline=True)
    data = read(dest)
    assert data.endswith("\n")
    assert data.strip() == content


def test_overwrite_replaces_file(tmp_path):
    dest = tmp_path / "file.txt"
    write(dest, "first")
    # write again with different content
    write(dest, "second")
    assert read(dest).strip() == "second"
