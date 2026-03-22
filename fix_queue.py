import os

call_file = 'YUKIMUSIC/core/call.py'
with open(call_file, 'r') as f:
    code = f.read()

# Ye background task gaane ka time check karega
queue_manager_code = """
    async def queue_monitor(self):
        import asyncio
        from YUKIMUSIC.misc import db
        while True:
            await asyncio.sleep(5)
            try:
                for chat_id in list(db.keys()):
                    if db.get(chat_id):
                        sec = db[chat_id][0].get('seconds', 0)
                        # Check karo gaana live toh nahi hai aur time kitna bacha hai
                        if isinstance(sec, int) and sec > 0:
                            db[chat_id][0]['played'] = db[chat_id][0].get('played', 0) + 5
                            # Gaana khatam! Auto-skip ya leave trigger karo
                            if db[chat_id][0]['played'] >= sec:
                                try:
                                    await self.change_stream(self.one, chat_id)
                                except Exception:
                                    pass
            except Exception:
                pass
"""

if 'async def queue_monitor' not in code:
    # Task ko function mein dalo
    code = code.replace('    async def start(self):', queue_manager_code + '\n    async def start(self):\n')
    
    # Task ko bot ke start hone par chalu kar do
    if 'await self.one.start()' in code:
        code = code.replace('await self.one.start()', 'await self.one.start()\n        import asyncio\n        asyncio.create_task(self.queue_monitor())')
    
    with open(call_file, 'w') as f:
        f.write(code)
    print("✅ OPERATION SUCCESS: Auto-Queue Monitor inject ho gaya!")
else:
    print("⚠️ Pehle se injected hai!")
