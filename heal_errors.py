import os
import re

dummy_classes = """
class AlreadyJoinedError(Exception): pass
class NoActiveGroupCall(Exception): pass
class TelegramServerError(Exception): pass
"""

for file in ['YUKIMUSIC/core/call.py', 'YUKIMUSIC/__main__.py']:
    if not os.path.exists(file): continue
    with open(file, 'r') as f:
        code = f.read()
    
    # Purane imports ko nikal feko
    code = re.sub(r'from pytgcalls\.exceptions import \([^)]+\)', '', code)
    code = re.sub(r'from pytgcalls\.exceptions import .*', '', code)
    
    # Nakli classes laga do
    if "class AlreadyJoinedError" not in code:
        code = dummy_classes + "\n" + code
        
    with open(file, 'w') as f:
        f.write(code)

print("✅ OPERATION SUCCESS: Nakli Errors Inject ho gaye! Ab Bot Start hoga.")
