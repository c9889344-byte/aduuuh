from Zohun import bot
from Zohun.helpers import CMD, ButtonUtils, Emoji


@CMD.UBOT("alive")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    query = "alive"
    try:
        inline = await ButtonUtils.send_inline_bot_result(
            message, message.chat.id, bot.me.username, query
        )
        if inline:
            return await message.delete()
    except Exception as error:
        return await message.reply(f"{em.gagal}Error: {str(error)}")
