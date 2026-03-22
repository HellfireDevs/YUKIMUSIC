import os
import re

file_path = 'venv/lib/python3.11/site-packages/pykeyboard/inline_keyboard.py'

if os.path.exists(file_path):
    with open(file_path, 'r') as f:
        code = f.read()
    
    # File ke andar jitne bhi ALL_CAPS words hain, unko pakdo
    constants = set(re.findall(r'\b[A-Z_]{4,}\b', code))
    
    # Python ke main keywords ko mat chhedna
    ignore = {'TRUE', 'FALSE', 'NONE', 'INLINEKEYBOARDMARKUP', 'INLINEKEYBOARDBUTTON'}
    
    # Saare missing flags ko "✨" bana do
    definitions = "\n".join([f'{c} = "✨"' for c in constants if c not in ignore])
    
    # Code ke ekdum upar inject maar do
    if 'FLAG_BELARUS = "✨"' not in code:
        new_code = definitions + "\n\n" + code
        with open(file_path, 'w') as f:
            f.write(new_code)
            
    print("✅ OPERATION SUCCESS: Saare missing Flags aur Emojis auto-create ho gaye!")
else:
    print("❌ Error: pykeyboard file nahi mili!")
