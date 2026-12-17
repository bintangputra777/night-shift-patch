#!/usr/bin/env python3
"""Entrypoint: copy the prebuilt night-shift patch to /output/entry.png."""
import os, shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "assets", "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print("wrote /output/entry.png (1024x1024 night shift patch)")

if __name__ == "__main__":
    main()
