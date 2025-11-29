from hydrogram.errors import MessageTooLong
from config import GROQ_API_KEY
from Zohun.helpers import CMD, Emoji, Tools

__MODULES__ = "Chord"
__HELP__ = """<blockquote>Command Help **Chord**</blockquote>

<blockquote>**Find chord song**</blockquote>
    **You can get chord from the songs**
        `{0}chord` (title)

<blockquote>**Find lyrics song**</blockquote>
    **You can get lyrics from the songs**
        `{0}lirik` (title)
 
<b>   {1}</b>
"""


@CMD.UBOT("chord")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    return await message.reply(f"{em.gagal}**Chord API is not available.**")


@CMD.UBOT("lirik")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    return await message.reply(f"{em.gagal}**Lyrics API is not available.**")
