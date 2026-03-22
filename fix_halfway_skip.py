import os

call_file = 'YUKIMUSIC/core/call.py'
if os.path.exists(call_file):
    with open(call_file, 'r') as f:
        code = f.read()

    # Purana kachra monitor dhoondho aur mitao
    start_idx = code.find('    async def queue_monitor(self):')
    end_idx = code.find('    async def start(self):')

    if start_idx != -1 and end_idx != -1:
        code = code[:start_idx] + code[end_idx:]

    # Ekdum Real-Time Accurate Monitor Inject karo
    new_monitor = """
    async def queue_monitor(self):
        import asyncio, time
        from YUKIMUSIC.misc import db
        while True:
            await asyncio.sleep(1)
            try:
                for chat_id in list(db.keys()):
                    if db.get(chat_id):
                        sec = db[chat_id][0].get('seconds', 0)
                        if isinstance(sec, int) and sec > 0:
                            now = time.time()
                            # System ka asli time record karo
                            if 'last_check' not in db[chat_id][0]:
                                db[chat_id][0]['last_check'] = now
                            
                            # Check karo pichle check se kitne real seconds beete hain
                            diff = now - db[chat_id][0]['last_check']
                            db[chat_id][0]['last_check'] = now
                            
                            # Asli time ko database mein jodo
                            db[chat_id][0]['played'] = db[chat_id][0].get('played', 0) + diff
                            
                            # Agar asli time limit cross ho gaya, toh next gaana
                            if db[chat_id][0]['played'] >= sec - 1:
                                db[chat_id][0]['played'] = 0
                                db[chat_id][0].pop('last_check', None)
                                try:
                                    await self.change_stream(self.one, chat_id)
                                except Exception:
                                    pass
            except Exception:
                pass
"""

    code = code.replace('    async def start(self):', new_monitor + '\n    async def start(self):')

    with open(call_file, 'w') as f:
        f.write(code)
    print("✅ OPERATION SUCCESS: Real-Time Swiss Watch Timer Inject ho gaya!")
else:
    print("❌ ERROR: call.py nahi mili!")
