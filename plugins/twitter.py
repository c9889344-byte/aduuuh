__MODULES__ = "Twitdl"
__HELP__ = """<blockquote>Command Help **Twitdl**</blockquote>

<blockquote>**Download media from twitter**</blockquote>
    **You can download any media from twitter**
        `{0}twdl` (url)

<b>   {1}</b>
"""

from config import GROQ_API_KEY
from Zohun.helpers import CMD, Emoji


@CMD.UBOT("twdl|twitter")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    return await message.reply(f"{em.gagal}**Twitter download API is not available.**")
