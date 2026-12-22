from datetime import datetime, date
from pathlib import Path

main_file = Path.home() / 'Desktop' / 'test.txt'

with open(main_file, 'r') as file:
    for line in file:
        print(line)