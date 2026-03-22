from hydrogram import filters
from hydrogram.types import Message

from YUKIMUSIC import app
from YUKIMUSIC.core.call import YUKI

welcome = 20
close = 30


@app.on_message(filters.video_chat_started, group=welcome)
@app.on_message(filters.video_chat_ended, group=close)
async def welcome(_, message: Message):
    await YUKI.stop_stream_force(message.chat.id)
