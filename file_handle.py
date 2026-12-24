from datetime import timedelta, date
from pathlib import Path
import os

# Date with YYYY-MM-DD Format
Today = date.today()
Today_str = Today.strftime("%Y-%m-%d")
Yesterday = Today - timedelta(days=1)
Yesterday_str = Yesterday.strftime("%Y-%m-%d")

main_file = Path.home() / 'Desktop' / f'{Today_str}.txt'
old_file = Path.home() / 'Desktop' / f'{Yesterday_str}.txt'
output_dir = Path.home() / 'Documents' / 'daily'

# Check if there is any file from yesterday
if Path.is_file(old_file):
    Document_text = Path.read_text(self=old_file)
    
    # Month folder comes from the journal's date
    month_dir = output_dir / f'{Yesterday:%Y-%B}'
    month_dir.mkdir(parents=True, exist_ok=True)

    # If there is a file on saves folder with the same date (duplicate files)
    if Path.is_file(month_dir/f'{Yesterday_str}.txt'):
        # Save the file alongside a new number
        num = 1
        while Path.is_file(month_dir/f'{Yesterday_str}({num}).txt'):
            num += 1
        output_file = month_dir/f'{Yesterday_str}({num}).txt'
        Path.write_text(self=output_file, data=Document_text)
        print(f"{output_file} Has Been Created!")  
    else:
        # Save the New file
        output_file = month_dir/f'{Yesterday_str}.txt'
        Path.write_text(self=output_file, data=Document_text) 
        print(f"{output_file} Has Been Created!")
    # Remove the yesterday file after backup
    os.remove(old_file)
    print("Old File Deleted")

if Path.is_file(main_file):
    print(f'File {main_file} already exists')
else:
    with open(main_file, 'w') as file:
        print(f'File {main_file} has created')