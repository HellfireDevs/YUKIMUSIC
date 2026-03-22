import os

call_file = 'YUKIMUSIC/core/call.py'
if os.path.exists(call_file):
    with open(call_file, 'r') as f:
        code = f.read()

    # 1. Jo import error de raha hai, usko hamesha ke liye uda do
    new_code = code.replace('from YUKIMUSIC.core.bot import app', '')

    # 2. Main bot (app) ki jagah Assistant (self.one) se message bhijwao
    new_code = new_code.replace('await app.send_message(', 'await self.one.send_message(')

    if new_code != code:
        with open(call_file, 'w') as f:
            f.write(new_code)
        print("✅ OPERATION SUCCESS: Import Error ki mkc! Ab Kalu Don khud message bhejega.")
    else:
        print("⚠️ Kuch change nahi hua (Shayad code pehle jaisa nahi tha).")
else:
    print("❌ ERROR: call.py nahi mili!")
