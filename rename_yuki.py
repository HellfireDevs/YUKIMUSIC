import os

# 1. Pehle saari files ke andar ka text badlo
for root, dirs, files in os.walk('.'):
    # Faltu folders (git, pycache, venv) ko chhod do
    if '.git' in root or '__pycache__' in root or 'venv' in root:
        continue
    for file in files:
        if file.endswith(('.py', '.txt', '.md', '.env', '.yml', '.sample')):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                if 'YUKI' in content or 'yuki' in content:
                    # Case sensitive replacement
                    content = content.replace('YUKI', 'YUKI')
                    content = content.replace('yuki', 'yuki')
                    content = content.replace('Yuki', 'Yuki')
                    
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
            except Exception:
                pass

# 2. Ab main folder ka naam badlo (YUKIMUSIC -> YUKIMUSIC)
if os.path.exists('YUKIMUSIC'):
    os.rename('YUKIMUSIC', 'YUKIMUSIC')
    print("✅ Folder Renamed: YUKIMUSIC ab YUKIMUSIC ban gaya!")

print("✅ OPERATION SUCCESS: Har jagah YUKI ab YUKI ban chuka hai! 🌸")
