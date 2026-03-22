import os
import re

file_path = 'YUKIMUSIC/core/call.py'

if os.path.exists(file_path):
    with open(file_path, 'r') as f:
        code = f.read()
    
    # 1. Purane decorators ko comment out karo (on_kicked, on_closed, on_left)
    patterns = [
        r'@self\.(one|two|three|four|five)\.on_kicked\(\)',
        r'@self\.(one|two|three|four|five)\.on_closed_voice_chat\(\)',
        r'@self\.(one|two|three|four|five)\.on_left\(\)'
    ]
    
    for p in patterns:
        code = re.sub(p, '# Decorator removed in V2', code)
        
    with open(file_path, 'w') as f:
        f.write(code)
    
    print("✅ OPERATION SUCCESS: Unsupported decorators saaf ho gaye!")
else:
    print("❌ Error: call.py nahi mili!")
