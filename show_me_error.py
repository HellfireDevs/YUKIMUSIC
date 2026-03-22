import os

# Hamari main files jahan play logic hota hai
files = [
    'YUKIMUSIC/plugins/play/play.py', 
    'YUKIMUSIC/utils/stream/stream.py',
    'YUKIMUSIC/core/call.py'
]

for f_path in files:
    if not os.path.exists(f_path): continue
    with open(f_path, 'r') as f:
        code = f.read()
    
    # Error ko log mein print karne ka jugaad (Traceback injection)
    code = code.replace('except Exception:', 'except Exception as e:\n        import traceback\n        print(traceback.format_exc())')
    code = code.replace('except Exception as e:', 'except Exception as e:\n        import traceback\n        print(traceback.format_exc())')
    
    with open(f_path, 'w') as f:
        f.write(code)

print("✅ OPERATION SUCCESS: Ab bot logs mein asli error batayega!")
