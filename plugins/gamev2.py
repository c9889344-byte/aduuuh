from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "Game v2"
__HELP__ = """
<blockquote>Bantuan Untuk gamev2

perintah : <code>{0}gamev2</code>
   untuk memunculkan game random 2

note: jumlah menu game cuma 3</blockquote>
"""


@CMD.UBOT("gamev2")
async def game_cmd(client, message):
    try:
        X = await client.get_inline_bot_results("gamebot")
        msg = message.reply_to_message or message
        random_indeX = random.randint(0, len(X.results) - 1)
        await client.send_inline_bot_result(
            message.chat.id, X.query_id, X.results[random_indeX].id, reply_to_message_id=msg.id
        )
    except Exception as error:
        await message.reply(error)
