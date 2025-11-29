from config import GROQ_API_KEY
from Zohun.helpers import CMD, Emoji

__MODULES__ = "Stalking"
__HELP__ = """<blockquote>Command Help **Stalking** </blockquote>

<blockquote>**Stalking instagram**</blockquote>
    **Stalk user insagram with name or username**
        `{0}stalkig` (name)

<blockquote>**Stalking tiktok**</blockquote>
    **Stalk user tiktok with name or username**
        `{0}stalktt` (name)

<blockquote>**Stalking twitter**</blockquote>
    **Stalk user twitter with name or username**
        `{0}stalktw` (name)

<blockquote>**Stalking youtube**</blockquote>
    **Stalk user youtube with name or username**
        `{0}stalkyt` (name)

<b>   {1}</b>
"""


@CMD.UBOT("stalkig|stalktt|stalktw|stalkyt")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    return await message.reply(f"{em.gagal}**Stalk API is not available.**")
