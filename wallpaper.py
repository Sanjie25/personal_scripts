#!/usr/bin/env python
import pathlib
import random
import subprocess
import time

pictures_folder = pathlib.Path.home() / "Pictures"
files = [
    file
    for file in list(pictures_folder.iterdir())
    if file.suffix in [".jpg", ".png", ".jpeg", ".gif", ".webp"]
]
mins: int = 5  # minutes

while True:
    current_file = random.choice(files)
    subprocess.run(["swww", "img", "--transition-type", "grow", current_file])
    time.sleep(mins * 60)
