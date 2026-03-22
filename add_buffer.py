import os

call_file = 'YUKIMUSIC/core/call.py'
if os.path.exists(call_file):
    with open(call_file, 'r') as f:
        code = f.read()

    # Pichli baar humne sec - 1 rakha tha, ab usko sec + 2 kar rahe hain 
    # (Total 3 seconds ka extra time gaana poora hone ke liye)
    new_code = code.replace('played >= (sec - 1)', 'played >= (sec + 2)')

    if new_code != code:
        with open(call_file, 'w') as f:
            f.write(new_code)
        print("✅ OPERATION SUCCESS: 3 Seconds ka extra buffer add ho gaya!")
    else:
        print("⚠️ Kuch change nahi hua (Shayad pehle hi badal diya tha).")
else:
    print("❌ ERROR: call.py nahi mili!")
