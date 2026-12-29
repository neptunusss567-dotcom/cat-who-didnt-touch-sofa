# Rebuild entry: a black cat with a smug alibi, thread still on its paw,
# beside a cream sofa with a cat-shaped hole torn through the cushion.
import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
source = os.path.join(here, "entry.png")
with open(source, "rb") as f:
    header = f.read(8)
if header != b"\x89PNG\r\n\x1a\n":
    raise SystemExit("entry.png is not a PNG")
if os.path.getsize(source) > 1024 * 1024:
    raise SystemExit("entry.png is over 1 MiB")
out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else os.path.join(here, "output")
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(source, os.path.join(out_dir, "entry.png"))
