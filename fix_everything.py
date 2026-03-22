import os

def fix_it(path):
    if not os.path.exists(path): return
    with open(path, 'r') as f:
        lines = f.readlines()
    
    new_lines = []
    for i in range(len(lines)):
        line = lines[i]
        
        # 1. Meri pichli daali hui kachra lines ko skip karo (Indentation kalesh ki jad)
        if 'import traceback' in line or 'print(traceback.format_exc())' in line:
            continue
            
        # 2. AttributeError Fix (PyTgCalls V2 update handling)
        if 'update.chat_id' in line:
            line = line.replace('update.chat_id', 'update.call.chat_id')
            
        # 3. Indentation Auto-Fix (Ensuring lines after 'except:' are correctly indented)
        if i > 0 and ('except' in lines[i-1] and ':' in lines[i-1]):
            indent = len(lines[i-1]) - len(lines[i-1].lstrip())
            line = ' ' * (indent + 4) + line.lstrip()
            
        new_lines.append(line)
        
    with open(path, 'w') as f:
        f.writelines(new_lines)

# Saari problematic files ko ek sath lapet lo
fix_it('YUKIMUSIC/plugins/play/play.py')
fix_it('YUKIMUSIC/core/call.py')
fix_it('YUKIMUSIC/utils/stream/stream.py')

print("✅ DONE! Kachra saaf, Indentation sahi, aur AttributeError ka bypass lag gaya!")
