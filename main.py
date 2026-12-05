"""Publish the prepared 4 December 2026 news board.

The sandbox has no network and a read-only repository, so this
copies the bundled entry.png into the output directory byte for byte.
"""

import os
import shutil


def publish_board() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"), os.path.join(out_dir, "entry.png"))
    print("published entry.png")


if __name__ == "__main__":
    publish_board()
