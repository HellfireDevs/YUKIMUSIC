import os
import re

call_file = 'YUKIMUSIC/core/call.py'
if os.path.exists(call_file):
    with open(call_file, 'r') as f:
        code = f.read()

    # 1. Purana failure wala monitor saaf karo
    code = re.sub(r'    async def queue_monitor\(self\):.*?    async def start\(self\):', '    async def start(self):', code, flags=re.DOTALL)

    # 2. Apna Naya "True Timer" Monitor Inject Karo
    perfect_monitor = """
    async def queue_monitor(self):
        import asyncio
        from YUKIMUSIC.misc import db
        from YUKIMUSIC.core.bot import app
        from pytgcalls.types import MediaStream
        
        while True:
            await asyncio.sleep(2)
            try:
                for chat_id in list(db.keys()):
                    if db.get(chat_id):
                        sec = db[chat_id][0].get('seconds', 0)
                        
                        # ✨ THE FIX: Hum apna khud ka timer database me banayenge aur usko badhayenge
                        if 'yuki_timer' not in db[chat_id][0]:
                            db[chat_id][0]['yuki_timer'] = 0
                        
                        # Har 2 sec mein apne timer ko aage badhao
                        db[chat_id][0]['yuki_timer'] += 2
                        current_time = db[chat_id][0]['yuki_timer']
                        
                        if isinstance(sec, int) and sec > 0:
                            if current_time >= (sec + 2): # Asli time check!
                                db[chat_id][0]['yuki_timer'] = 0 # Agle gaane ke liye reset
                                print(f"[AUTO-SKIP] Song complete in {chat_id}! Action triggered.")
                                
                                try:
                                    db[chat_id].pop(0) # List se current gaana uda do
                                except:
                                    pass
                                    
                                if not db.get(chat_id): # Agar Queue Khali hai (Last song tha)
                                    try:
                                        await self.one.leave_call(chat_id) # Kalu Don GET OUT!
                                    except Exception as e:
                                        pass
                                    try:
                                        await app.send_message(
                                            chat_id, 
                                            "» ᴍᴜsɪᴄ ᴇɴᴅᴇᴅ, ᴀssɪsᴛᴀɴᴛ ʟᴇᴀᴠɪɴɢ ᴠᴄ. 🎈\\n\\n**» ᴘᴏᴡᴇʀᴇᴅ ʙʏ : 𝐒 𝛖 𝐝 ֟፝ᥱ 𝛆 𝛒**"
                                        )
                                    except:
                                        pass
                                else: # Agar Queue me NEXT gaana hai
                                    next_song = db[chat_id][0]
                                    db[chat_id][0]['yuki_timer'] = 0 # Reset new song timer
                                    try:
                                        stream = MediaStream(next_song['file'])
                                        await self.one.play(chat_id, stream)
                                        await app.send_message(
                                            chat_id, 
                                            f"» ɴᴏᴡ ᴘʟᴀʏɪɴɢ ɴᴇxᴛ: **{next_song.get('title', 'Unknown Track')}** 🎵"
                                        )
                                    except Exception as e:
                                        print(f"[ERROR playing next] {e}")
            except Exception as e:
                pass
"""
    
    code = code.replace('    async def start(self):', perfect_monitor + '\n    async def start(self):')

    with open(call_file, 'w') as f:
        f.write(code)
    print("✅ OPERATION SUCCESS: True Timer Monitor Set! Ab Kalu Don pakka leave karega.")
else:
    print("❌ ERROR: call.py nahi mili!")
