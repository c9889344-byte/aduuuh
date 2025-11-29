import os
from config import GROQ_API_KEY
from Zohun.helpers import CMD, Emoji, Tools

__MODULES__ = "Brat"
__HELP__ = """
 Brat
 • `{0}brat` [Reply chat]: Teks bikin stiker 
 • `{0}bratvi`: Teks bikin video
 {1} 
"""


@CMD.UBOT("brat")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    return await message.reply(f"**{em.gagal} Brat sticker API is not available.**")


@CMD.UBOT("bratvi")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    return await message.reply(f"**{em.gagal} Brat video API is not available.**")
