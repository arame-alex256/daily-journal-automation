from datetime import timedelta, date
from pathlib import Path

# Date with YYYY-MM-DD Format
Today = date.today()
Today_str = Today.strftime("%Y-%m-%d")
Yesterday = Today - timedelta(days=1)
Yesterday_str = Yesterday.strftime("%Y-%m-%d")

main_file = Path.home() / 'Desktop' / f'{Today_str}.txt'
old_file = Path.home() / 'Desktop' / f'{Yesterday_str}.txt'

if Path.is_file(old_file):
    Document_text = Path.read_text(self=old_file)
    print(Document_text)

if Path.is_file(main_file):
    print(f'File {main_file} already exists')
else:
    with open(main_file, 'w') as file:
        print(f'File {main_file} has created')