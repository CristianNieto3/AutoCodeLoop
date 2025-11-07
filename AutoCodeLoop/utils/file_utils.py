"""Small helpers to read and write text files safely and portably."""
from pathlib import Path
import os
import tempfile
from typing import Union

PathLike = Union[str, Path]


def write(path: PathLike, content: str, *, ensure_final_newline: bool = True, encoding: str = "utf-8") -> None:
    """Atomically write `content` to `path`.

    - Ensures parent directories exist.
    - Writes to a temp file in the same directory, fsyncs, then atomically
      replaces the destination (safe on Windows and POSIX via os.replace).
    - Optionally ensures the file ends with a final newline.
    """

    dest = Path(path) #path object
    dest.parent.mkdir(parents= True, exist_ok = True)  #access parent directory

    if ensure_final_newline and not content.endswith("\n"):
        content = content + "\n"

    #create a temp file in same directory
    fd = None
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode ="w", encoding=encoding, dir=str(dest.parent), delete = False
        ) as tf:
            fd = tf.fileno()
            tmp_path = Path(tf.name)
            tf.write(content)
            tf.flush()
            os.fsync(fd)

        #atomic replace (works across platforms)
        os.replace(str(tmp_path), str(dest))
    except Exception:
        #clean up temp file on error if it exists
        if tmp_path and tmp_path.exists():
            try:
                tmp_path.unlink()
            except Exception:
                pass
        raise
            


def read(path: PathLike, *, encoding: str = "utf-8") -> str:
    return Path(path).read_text(encoding=encoding)


# Backwards-compatible aliases used elsewhere in the project
write_file = write
read_file = read
