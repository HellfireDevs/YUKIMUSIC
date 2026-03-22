import os

file_path = 'YUKIMUSIC/core/call.py'
if os.path.exists(file_path):
    with open(file_path, 'r') as f:
        lines = f.readlines()

    for i in range(len(lines)):
        if lines[i].strip() == 'try:':
            curr_indent = len(lines[i]) - len(lines[i].lstrip())
            # Agar agli line 'if config' hai, toh usko try ke andar dhakel do (4 spaces extra)
            if i + 1 < len(lines) and lines[i+1].strip().startswith('if config.STRING'):
                lines[i+1] = (' ' * (curr_indent + 4)) + lines[i+1].lstrip()

    with open(file_path, 'w') as f:
        f.writelines(lines)

    print("✅ OPERATION SUCCESS: Indentation error fix! 'if' statement ab 'try' ke andar hai.")
else:
    print("❌ ERROR: call.py nahi mili!")
