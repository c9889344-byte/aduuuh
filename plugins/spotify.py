__MODULES__ = "Spotipy"
__HELP__ = """<blockquote>Command Help **Spotipy**</blockquote> 

<blockquote>**Download song spotify**</blockquote>
    **You can download song in spotify from title or url**
        `{0}spotdl` (title/url)

<b>   {1}</b>
"""

from config import GROQ_API_KEY
from Zohun.helpers import CMD, Emoji


@CMD.UBOT("spotify|spotdl")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    return await message.reply(f"{em.gagal}**Spotify API is not available.**")
