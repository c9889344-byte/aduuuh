from config import GROQ_API_KEY
from Zohun.helpers import CMD, Emoji, Tools
import json

__MODULES__ = "Age"
__HELP__ = """<blockquote>Command Help **Age**</blockquote>

<blockquote>**Basic command** </blockquote>
    **You can get information about user from photo**
        `{0}age` (reply to photo)

<b>   {1}</b>
"""


@CMD.UBOT("age")
async def _(client, message):
    emo = Emoji(client)
    await emo.get()
    proses_ = await emo.get_costum_text()
    XD = await message.reply(f"{emo.proses}**{proses_[4]}**")
    if not message.reply_to_message:
        return await XD.edit(f"{emo.gagal}**Please reply to message photo!**")
    try:
        await XD.edit(f"{emo.gagal}**Age detection API is not available. Use `.ask` command for AI analysis instead.**")
    except Exception as exc:
        return await XD.edit(f"{emo.gagal}**{exc}**")
