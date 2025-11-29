__MODULES__ = "News"
__HELP__ = """<blockquote>Command Help **News**</blockquote>

<blockquote>**Basic Commands**</blockquote>
    **You can get news from CNN Indonesia**
        `{0}cnn`
    **You can get news from Detik**
        `{0}detik`
        
<b>   {1}</b>
"""

from Zohun.helpers import CMD, Emoji


@CMD.UBOT("detik|cnn")
async def _(_, message):
    em = Emoji(_)
    await em.get()
    return await message.reply(f"{em.gagal}**News API is not available.**")
