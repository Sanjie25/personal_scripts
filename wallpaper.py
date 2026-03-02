#!/usr/bin/env python
import pathlib
import random
import subprocess
import time
import sys


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(f"Setting wallpaper to: {sys.argv[1]}")
        try:
            subprocess.run(["swww", "img", "--transition-type", "wave", sys.argv[1]])
        except Exception as e:
            print(f"Invalid Use: {e}")
            sys.exit(1)

        print("Applying material theme...")
        subprocess.run(["matugen", "image", sys.argv[1]])
    else:
        pictures_folder = pathlib.Path.home() / "Pictures"
        files = [
            file
            for file in list(pictures_folder.iterdir())
            if file.suffix in [".jpg", ".png", ".jpeg", ".gif", ".webp"]
        ]
        mins = 5  # minutes

        while True:
            files.extend(
                [file for file in list(pictures_folder.iterdir()) if file not in files]
            )
            current_file = random.choice(files)
            subprocess.run(["swww", "img", "--transition-type", "wave", current_file])
            subprocess.run(["matugen", "image", current_file])
            time.sleep(mins * 60)
