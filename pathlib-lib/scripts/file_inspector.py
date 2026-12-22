from pathlib import Path


base_dir = Path(__file__).resolve().parent.parent

csv_dir = base_dir/'data' / 'sales.csv'

file = Path("data/sales.csv")

my = file.read_text()
print(my)
print(file.read_text())

print('Base Directory: ', base_dir)
print('File name: ', csv_dir.name)
print('File Stem: ', csv_dir.stem)
print('File Extention: ', csv_dir.suffix)
print('file Exists: ', csv_dir.exists())
print('Is File: ', csv_dir.is_file())
print('File Size: ', csv_dir.stat().st_size)
print('Absolute Path: ', csv_dir.resolve())
print('Parent Directory: ', csv_dir.resolve().parent)
print('\nFile contents: ')

with open(csv_dir, 'r', encoding='utf-8') as file:
    print(file.read())

