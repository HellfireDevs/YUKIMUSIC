import os
import re

files_to_fix = [
    'YUKIMUSIC/core/call.py',
    'YUKIMUSIC/utils/stream/stream.py'
]

for file_path in files_to_fix:
    if not os.path.exists(file_path): continue
    with open(file_path, 'r') as f:
        code = f.read()
    
    # 1. Purane Quality Imports ko goli maaro
    code = re.sub(r'from pytgcalls\.types\.input_stream\.quality import .*', '', code)
    
    # 2. MediaStream ke andar ke saare purane kachre (arguments) saaf karo
    # Ye regex MediaStream(...) ke andar jo bhi faltu parameters hain unhe hata dega
    code = re.sub(r'MediaStream\([^)]*?audio_parameters=[^,)]*', 'MediaStream(', code)
    code = re.sub(r'MediaStream\([^)]*?video_parameters=[^,)]*', 'MediaStream(', code)
    code = re.sub(r'MediaStream\([^)]*?additional_ffmpeg_parameters=[^,)]*', 'MediaStream(', code)
    
    # Cleanup double commas like (link, , )
    code = code.replace(', ,', ',').replace('(,', '(').replace(', )', ')')
    
    with open(file_path, 'w') as f:
        f.write(code)

print("✅ OPERATION SUCCESS: Audio Engine V2 ke liye ekdum makkhan ho gaya!")
