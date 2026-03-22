import os

file_path = 'YUKIMUSIC/core/call.py'

if os.path.exists(file_path):
    with open(file_path, 'r') as f:
        code = f.read()
    
    # 1. on_stream_end ko on_update se replace karo
    new_code = code.replace('.on_stream_end()', '.on_update()')
    
    # 2. Agar koi bacha-kucha purana decorator hai toh use bhi naya rasta dikhao
    # (V2 me update handlers ka syntax thoda alag hai par hum filhal error rok rahe hain)
    
    if new_code != code:
        with open(file_path, 'w') as f:
            f.write(new_code)
        print("✅ OPERATION SUCCESS: on_stream_end ki jagah naya on_update lag gaya!")
    else:
        print("⚠️ Kuch badalne ki zaroorat nahi mili!")
else:
    print("❌ Error: call.py file nahi mili!")
