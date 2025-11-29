__MODULES__ = "Pindl"
__HELP__ = """<blockquote>Command Help **Pindl**</blockquote>

<blockquote>**Search media from pinterest** </blockquote>
    **You can download media from pinterest from title or url**
        `{0}pindl` (title/url)

<b>   {1}</b>
"""

from config import GROQ_API_KEY
from Zohun.helpers import CMD, Emoji


@CMD.UBOT("pinterest|pindl")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    return await message.reply(f"{em.gagal}**Pinterest API is not available.**")
