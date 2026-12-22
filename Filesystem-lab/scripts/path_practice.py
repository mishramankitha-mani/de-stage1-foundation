from pathlib import Path

script = Path(__file__).resolve()

print('Script: ', script)

print('Parent 1: ', script.parent)

print('Parent 2: ', script.parent.parent)

print('Parent 3: ', script.parent.parent.parent)

print('Current Working Directory: ', Path.cwd())
