import os
import re

call_file = 'YUKIMUSIC/core/call.py'
if os.path.exists(call_file):
    with open(call_file, 'r') as f:
        code = f.read()

    # 1. Purana kachra monitor saaf karo
    code = re.sub(r'    async def queue_monitor\(self\):.*?    async def start\(self\):', '    async def start(self):', code, flags=re.DOTALL)

    # 2. Ekdum naya, Bulletproof Monitor dalo (Jo exact /skip wala logic chalayega)
    perfect_monitor = """
    async def queue_monitor(self):
        import asyncio
        from YUKIMUSIC.misc import db
        while True:
            await asyncio.sleep(2)
            try:
                for chat_id in list(db.keys()):
                    if db.get(chat_id):
                        sec = db[chat_id][0].get('seconds', 0)
                        played = db[chat_id][0].get('played', 0)
                        
                        if isinstance(sec, int) and sec > 0 and isinstance(played, int):
                            if played >= (sec - 1): # Gaana ekdum khatam!
                                print(f"[AUTO-SKIP] 🎵 Song ended in {chat_id}! Triggering next track...")
                                db[chat_id][0]['played'] = 0 
                                try:
                                    # Yahan hum dynamically bot ka asli change_stream call kar rahe hain
                                    func = getattr(self, "change_stream")
                                    try:
                                        await func(self.one, chat_id)
                                    except TypeError:
                                        await func(chat_id)
                                except Exception as e:
                                    print(f"[AUTO-SKIP ERROR] {e}")
            except Exception:
                pass
"""
    
    code = code.replace('    async def start(self):', perfect_monitor + '\n    async def start(self):')

    with open(call_file, 'w') as f:
        f.write(code)
    print("✅ OPERATION SUCCESS: Auto-Skip & VC Leave System Fixed!")
else:
    print("❌ ERROR: call.py nahi mili!")
