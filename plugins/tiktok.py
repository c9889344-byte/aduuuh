__MODULES__ = "Tiktokdl"
__HELP__ = """<blockquote>Command Help Tiktokdl**</blockquote>

<blockquote>**Download media from tiktok**</blockquote>
    **You can download media from tiktok without watermark,
    or download media from url**
        `{0}ttdl` (url)

<b>   {1}</b>
"""

from config import GROQ_API_KEY
from Zohun.helpers import CMD, Emoji


@CMD.UBOT("tiktok|ttdl")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    return await message.reply(f"{em.gagal}**TikTok download API is not available.**")
