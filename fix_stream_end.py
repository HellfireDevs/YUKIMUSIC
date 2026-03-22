import os
import re

file_path = 'YUKIMUSIC/core/call.py'

if os.path.exists(file_path):
    with open(file_path, 'r') as f:
        code = f.read()
    
    # 1. Purane import ko goli maaro
    code = re.sub(r'from pytgcalls\.types\.stream import StreamAudioEnded\n?', '', code)
    
    # 2. Jo 'if' condition error de rahi hai, usko bhi uda do
    code = re.sub(r'[ \t]*if not isinstance\(update, StreamAudioEnded\):\n[ \t]*return\n?', '', code)
    
    with open(file_path, 'w') as f:
        f.write(code)
    
    print("✅ OPERATION SUCCESS: StreamAudioEnded ki mkc! Ab next gaana makkhan chalega.")
else:
    print("❌ Error: call.py file mili hi nahi bhai!")
