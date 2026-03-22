import os

file_path = 'venv/lib/python3.11/site-packages/pykeyboard/inline_keyboard.py'

if os.path.exists(file_path):
    with open(file_path, 'r') as f:
        code = f.read()
    
    # Ye nakli import ko uda do
    code = code.replace('from hydrogram.emoji import *', '# goli maar di')
    code = code.replace('from pyrogram.emoji import *', '# goli maar di')
    
    with open(file_path, 'w') as f:
        f.write(code)
    
    print("✅ OPERATION SUCCESS: Emoji wale module ka the end! 💥")
else:
    print("❌ Error: pykeyboard ki file nahi mili!")
