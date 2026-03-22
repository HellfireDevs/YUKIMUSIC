import os

def fix_indentation(file_path):
    if not os.path.exists(file_path):
        return
    with open(file_path, 'r') as f:
        lines = f.readlines()

    for i in range(len(lines)):
        # Agar line mein except hai, toh uske neeche wali lines ko indent karo
        if 'except' in lines[i] and ':' in lines[i]:
            indent = len(lines[i]) - len(lines[i].lstrip())
            
            # Agli 2 lines check karo agar wo traceback injection hain
            for offset in [1, 2]:
                if i + offset < len(lines):
                    next_line = lines[i+offset].strip()
                    if next_line.startswith('import traceback') or next_line.startswith('print(traceback.format_exc())'):
                        lines[i+offset] = ' ' * (indent + 4) + next_line + '\n'

    with open(file_path, 'w') as f:
        f.writelines(lines)

files = [
    'YUKIMUSIC/plugins/play/play.py',
    'YUKIMUSIC/core/call.py',
    'YUKIMUSIC/utils/stream/stream.py'
]

for f in files:
    fix_indentation(f)
    print(f"✅ Fixed indentation in: {f}")
