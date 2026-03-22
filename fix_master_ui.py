import os
import re

call_file = 'YUKIMUSIC/core/call.py'
if os.path.exists(call_file):
    with open(call_file, 'r') as f:
        code = f.read()

    # Purana custom monitor saaf karo
    code = re.sub(r'    async def queue_monitor\(self\):.*?    async def start\(self\):', '    async def start(self):', code, flags=re.DOTALL)

    # Ekdum perfect monitor jo sidha tere 'change_stream' ko hit karega
    perfect_monitor = """
    async def queue_monitor(self):
        import asyncio
        from YUKIMUSIC.misc import db
        from YUKIMUSIC.utils.database import group_assistant
        while True:
            await asyncio.sleep(2)
            try:
                for chat_id in list(db.keys()):
                    if db.get(chat_id):
                        sec = db[chat_id][0].get('seconds', 0)
                        
                        if 'yuki_timer' not in db[chat_id][0]:
                            db[chat_id][0]['yuki_timer'] = 0
                            
                        db[chat_id][0]['yuki_timer'] += 2
                        current_time = db[chat_id][0]['yuki_timer']
                        
                        if isinstance(sec, int) and sec > 0:
                            if current_time >= (sec + 2):
                                # Agle trigger ko roko
                                db[chat_id][0]['yuki_timer'] = 0
                                print(f"[AUTO-SKIP] Time's up for {chat_id}! Calling original UI logic...")
                                try:
                                    # Asli jadoo: Tere code ka original function call karo!
                                    assistant = await group_assistant(self, chat_id)
                                    await self.change_stream(assistant, chat_id)
                                except Exception as e:
                                    print(f"[UI ERROR] {e}")
            except Exception:
                pass
"""
    code = code.replace('    async def start(self):', perfect_monitor + '\n    async def start(self):')

    with open(call_file, 'w') as f:
        f.write(code)
    print("✅ OPERATION SUCCESS: Asli UI aur End Message link ho gaya!")
else:
    print("❌ ERROR: call.py nahi mili!")
