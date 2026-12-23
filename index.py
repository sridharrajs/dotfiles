import os
from shutil import copy2
import pathlib


# ~ location
HOME = str(pathlib.Path.home())

# folder this script is in, so it works from any directory
REPO = pathlib.Path(__file__).resolve().parent

ignore_list = [
    # Git specific meta
    '.git',
    'LICENSE',
    'README.md',

    'index.py', # script for copying the . files
    '.zshrc', # currently unsupported as it will overwrite the existing APPARIX configuration.
]

for dot_file in os.listdir(REPO):
  if dot_file in ignore_list:
    continue

  # copy2 only handles files
  if not (REPO / dot_file).is_file():
    print('Skipped (not a file)', dot_file)
    continue

  copy2(REPO / dot_file, HOME)
  print('Successfully copied', dot_file)
