import os 
from pathlib import Path


#Locate the current Directory
Base_Dir = Path(__file__).resolve().parent.parent

#construct the CSV file path
CSV_path = Base_Dir /"raw" /'sales.csv '

print("Working Directory: ", Path.cwd())
print("project Directory: ", Base_Dir)
print('CSV location: ', CSV_path)


#validate with file Availability
if not CSV_path.is_file():
    raise FileNotFoundError(
        f'Requested file not Found: {CSV_path}'
    )

#read the file

with CSV_path.open('r', encoding='utf-8') as file:
    print(file.read())



'''print("Current Working Directory: ")

print(os.getcwd())

print('\nScript Location: ')
print(__file__)


print('\nReading Sales Data: ')

with open(Base_Dir / 'raw' / 'sales.csv') as file:
    print(file.read())'''