import os

files = [
    'YUKIMUSIC/plugins/play/play.py',
    'YUKIMUSIC/utils/stream/stream.py'
]

for f_path in files:
    if not os.path.exists(f_path): continue
    with open(f_path, 'r') as f:
        code = f.read()
    
    # Error message ko badal kar asli error (e) dikhane ke liye
    # Ye logic 'AttributeError' ko Telegram pe print karega
    code = code.replace('{type(e).__name__}', '{e}')
    code = code.replace('EXCEPTION : AttributeError', 'ERROR: {e}')
    
    with open(f_path, 'w') as f:
        f.write(code)

print("✅ OPERATION SUCCESS: Ab bot Telegram pe asli error batayega!")
