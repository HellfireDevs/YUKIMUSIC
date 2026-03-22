import os

files = [
    'YUKIMUSIC/core/call.py',
    'YUKIMUSIC/utils/stream/stream.py',
    'YUKIMUSIC/plugins/play/play.py'
]

for f_path in files:
    if not os.path.exists(f_path): continue
    with open(f_path, 'r') as f:
        code = f.read()
    
    # 1. Sabse bada badlav: join/change -> play
    code = code.replace('.join_group_call', '.play')
    code = code.replace('.change_stream', '.play')
    
    # 2. Leave call ka badlav
    code = code.replace('.leave_group_call', '.leave_call')
    
    # 3. StreamType hatao (V2 me ye argument nahi hota)
    code = code.replace(', stream_type=StreamType().pulse_stream', '')
    code = code.replace('stream_type=StreamType().pulse_stream', '')
    
    # 4. Error dikhane ka pakka jugaad
    code = code.replace('EXCEPTION : AttributeError', 'ERROR: {e}')
    
    with open(f_path, 'w') as f:
        f.write(code)

print("✅ OPERATION SUCCESS: V1 methods ka khatma! Ab V2 engine chalega.")
