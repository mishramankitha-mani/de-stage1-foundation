from pathlib import Path


Base_Dir = Path(__file__).resolve().parent.parent

Csv_path = Base_Dir / 'raw' / 'sales.csv'


File_Ext = Csv_path.suffix

file_name = Csv_path.name

print('File name: ', file_name)
print('File Extention: ', File_Ext)
print('File Exists: ', Csv_path.exists())
print('File Size:', Csv_path.stat().st_size)
print('Absolute Path: ', Csv_path.resolve())
print('Parent Directory: ',Csv_path.resolve().parent)

with open(Csv_path, 'r', encoding='utf-8') as file:
    print('\nFile contents: ')
    print(file.read())