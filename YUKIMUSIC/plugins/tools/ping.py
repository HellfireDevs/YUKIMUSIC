from datetime import datetime

from hydrogram import filters
from hydrogram.types import Message
from hydrogram.types import InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto
from config import *
from YUKIMUSIC import app
from YUKIMUSIC.core.call import YUKI
from YUKIMUSIC.utils import bot_sys_stats
from YUKIMUSIC.utils.decorators.language import language
from YUKIMUSIC.utils.inline import supp_markup
from config import BANNED_USERS


@app.on_message(filters.command("ping", prefixes=["/"]) & ~BANNED_USERS)
@language
async def ping_com(client, message: Message, _):
    start = datetime.now()
    response = await message.reply_video(
        video="https://files.catbox.moe/dygoyj.mp4",
        caption=_["ping_1"].format(app.mention),
    )
    pytgping = await YUKI.ping()
    UP, CPU, RAM, DISK = await bot_sys_stats()
    resp = (datetime.now() - start).microseconds / 1000
    await response.edit_text(
        _["ping_2"].format(resp, app.mention, UP, RAM, CPU, DISK, pytgping),
        reply_markup=supp_markup(_),
    )
