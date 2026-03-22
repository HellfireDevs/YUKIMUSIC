import os
import re

call_file = 'YUKIMUSIC/core/call.py'
if os.path.exists(call_file):
    with open(call_file, 'r') as f:
        code = f.read()

    # 1. Purana kachra saaf karo (Double speed wala monitor nikal fenko)
    code = re.sub(r'    async def queue_monitor\(self\):.*?    async def start\(self\):', '    async def start(self):', code, flags=re.DOTALL)
    code = code.replace('asyncio.create_task(self.queue_monitor())\n', '')
    code = code.replace('import asyncio\n        asyncio.create_task(self.queue_monitor())', '')

    # 2. Naya Passive (Shant) Monitor daalo jo sirf check karega, time badhayega nahi
    passive_monitor = """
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
                        
                        # Hum time add nahi karenge! Sirf check karenge.
                        if isinstance(sec, int) and sec > 0 and isinstance(played, int):
                            if played >= (sec - 2): # Gaana bas khatam hone wala hai
                                db[chat_id][0]['played'] = 0 # Zero karo taaki loop na bane
                                try:
                                    # Agla gaana lagao
                                    await self.play(self.one, chat_id)
                                except Exception:
                                    pass
            except Exception:
                pass
"""
    
    # Inject karo aur start karo
    code = code.replace('    async def start(self):', passive_monitor + '\n    async def start(self):\n        import asyncio\n        asyncio.create_task(self.queue_monitor())\n')

    with open(call_file, 'w') as f:
        f.write(code)
    print("✅ OPERATION SUCCESS: Double-speed timer khatam! Ab exact time pe gaana change hoga.")
else:
    print("❌ ERROR: call.py file mili hi nahi!")
