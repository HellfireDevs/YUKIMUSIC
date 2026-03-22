import os

plugin_dir = 'YUKIMUSIC/plugins'

for root, dirs, files in os.walk(plugin_dir):
    for file in files:
        if file.endswith('.py'):
            file_path = os.path.join(root, file)
            with open(file_path, 'r') as f:
                code = f.read()
            
            # Purane imports ko naya rasta dikhao
            new_code = code.replace('from pytgcalls.types.input_stream import AudioPiped, AudioVideoPiped', 'from pytgcalls.types import MediaStream')
            new_code = new_code.replace('from pytgcalls.types.input_stream import AudioVideoPiped', 'from pytgcalls.types import MediaStream')
            new_code = new_code.replace('from pytgcalls.types.input_stream import AudioPiped', 'from pytgcalls.types import MediaStream')
            
            # Usage ko bhi badal do
            new_code = new_code.replace('AudioVideoPiped', 'MediaStream')
            new_code = new_code.replace('AudioPiped', 'MediaStream')
            
            if new_code != code:
                with open(file_path, 'w') as f:
                    f.write(new_code)

print("✅ OPERATION SUCCESS: Saare plugins se purana kachra saaf aur MediaStream inject ho gaya!")
