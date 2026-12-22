from datetime import datetime, date
from pathlib import Path

# Date with YY-MM-DD Format
Today = date.today().strftime("%Y-%m-%d")

main_file = Path.home() / 'Desktop' / f'{Today}.txt'

if Path.is_file(main_file):
    print(f'File {main_file} already exists')
else:
    with open(main_file, 'w') as file:
        print(f'File {main_file} has created')