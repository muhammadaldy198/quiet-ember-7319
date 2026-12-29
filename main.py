"""Cat-Shaped Hole entry for make.fun cat sofa bounty."""
import os
import shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
assert os.path.getsize("/output/entry.png") <= 1024 * 1024
