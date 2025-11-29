__MODULES__ = "Img2text"
__HELP__ = """<blockquote>Command Help **Img2 Text**</blockquote>

<blockquote>**Get prompt from image**</blockquote>
    **Get prompt command for generate image from reply image**
        `{0}img2text` (reply to image)

<b>   {1}</b>
"""

from config import GROQ_API_KEY
from Zohun.helpers import CMD, Emoji, Tools


@CMD.UBOT("img2text")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    proses_ = await em.get_costum_text()
    prs = await message.reply_text(f"{em.proses}**{proses_[4]}**")
    return await prs.edit(f"{em.gagal}**Image to text API is not available. Use `.ask` command instead.**")
