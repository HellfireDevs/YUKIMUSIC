import os

file_path = 'YUKIMUSIC/core/call.py'
if os.path.exists(file_path):
    with open(file_path, 'r') as f:
        lines = f.readlines()

    with open(file_path, 'w') as f:
        for line in lines:
            # 1. Saare Tabs (\t) ko 4 spaces mein convert kar do
            line = line.replace('\t', '    ')
            
            # 2. if config.STRING wali line ko pakad kar ekdum line mein laao
            stripped = line.lstrip()
            if stripped.startswith('if config.STRING'):
                line = '        ' + stripped
                
            f.write(line)
            
    print("✅ OPERATION SUCCESS: Tabs aur Spaces ka kalesh the end!")
else:
    print("❌ ERROR: call.py nahi mili!")
