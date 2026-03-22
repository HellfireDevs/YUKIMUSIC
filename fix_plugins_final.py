import os
import re

plugin_dir = 'YUKIMUSIC/plugins'

# Dummy classes taaki agar plugin ke andar ye use ho rahe hon toh crash na ho
dummy_exceptions = """
class NoActiveGroupCall(Exception): pass
class TelegramServerError(Exception): pass
class AlreadyJoinedError(Exception): pass
"""

for root, dirs, files in os.walk(plugin_dir):
    for file in files:
        if file.endswith('.py'):
            file_path = os.path.join(root, file)
            with open(file_path, 'r') as f:
                code = f.read()
            
            # 1. Purane imports ko goli maaro (Bracketed aur Single dono)
            new_code = re.sub(r'from pytgcalls\.exceptions import \([^)]+\)', '', code)
            new_code = re.sub(r'from pytgcalls\.exceptions import .*', '', new_code)
            
            # 2. Agar file mein ye exceptions use ho rahe hain, toh dummy inject karo
            if any(x in new_code for x in ["NoActiveGroupCall", "TelegramServerError", "AlreadyJoinedError"]):
                if "class NoActiveGroupCall" not in new_code:
                    new_code = dummy_exceptions + "\n" + new_code
            
            if new_code != code:
                with open(file_path, 'w') as f:
                    f.write(new_code)

print("✅ OPERATION SUCCESS: Plugins se purane Errors saaf ho gaye! 💥")
