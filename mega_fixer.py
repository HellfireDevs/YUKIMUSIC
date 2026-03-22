import os
import re

def fix_file(file_path):
    if not os.path.exists(file_path):
        return
    with open(file_path, 'r') as f:
        lines = f.readlines()
    
    new_lines = []
    for i in range(len(lines)):
        line = lines[i]
        
        # 1. Indentation fix (import traceback ke liye)
        if 'import traceback' in line or 'print(traceback.format_exc())' in line:
            # Upar wali except line ki indentation check karo
            j = i - 1
            while j >= 0 and 'except' not in lines[j]:
                j -= 1
            if j >= 0:
                indent = len(lines[j]) - len(lines[j].lstrip())
                line = ' ' * (indent + 4) + line.lstrip()
        
        # 2. AttributeError Fix: update.chat_id -> update.call.chat_id (V2 logic)
        line = line.replace('update.chat_id', 'update.call.chat_id')
        
        new_lines.append(line)
        
    with open(file_path, 'w') as f:
        f.writelines(new_lines)

# Fix both main files
fix_file('YUKIMUSIC/core/call.py')
fix_file('YUKIMUSIC/utils/stream/stream.py')

print("✅ OPERATION SUCCESS: Indentation sahi ho gayi aur AttributeError ke dushman saaf!")
