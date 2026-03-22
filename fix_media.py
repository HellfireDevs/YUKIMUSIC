import os

files_to_fix = [
    'YUKIMUSIC/core/call.py',
    'YUKIMUSIC/utils/stream/stream.py',
    'YUKIMUSIC/__main__.py'
]

for file in files_to_fix:
    if not os.path.exists(file): continue
    with open(file, 'r') as f:
        code = f.read()
    
    # Imports aur Functions ko Naye MediaStream se replace kar rahe hain
    code = code.replace('AudioPiped, AudioVideoPiped', 'MediaStream')
    code = code.replace('AudioVideoPiped', 'MediaStream')
    code = code.replace('AudioPiped', 'MediaStream')
    
    with open(file, 'w') as f:
        f.write(code)

print("✅ OPERATION SUCCESS: AudioPiped gaya bhaad mein, Naya MediaStream aa gaya!")
