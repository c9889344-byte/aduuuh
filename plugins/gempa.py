__MODULES__ = "Gempa"
__HELP__ = """<blockquote>Command Help **Gempa**</blockquote>

<blockquote>**Get news gempa** </blockquote>
    **You can check information gempa today's**
        `{0}gempa` 

<b>   {1}</b>
"""

from config import GROQ_API_KEY
from Zohun.helpers import CMD, Emoji, Tools


@CMD.UBOT("gempa")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    return await message.reply(f"{em.gagal}**Earthquake API is not available.**")
