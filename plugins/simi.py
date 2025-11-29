from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB
import random
import requests
from hydrogram.enums import ChatAction, ParseMode
from hydrogram import filters
from hydrogram.types import Message

__MODULES__ = "Simi AI"
__HELP__ = """
<blockquote><b>Bantuan Untuk simi ai

perintah : <code>{0}simi</code>
    dapat mengobrol, tapi agak toXic</b></blockquote>
"""


@CMD.UBOT("simi")
async def chat_gpt(client, message):
    try:
        await client.send_chat_action(message.chat.id, ChatAction.TYPING)

        if len(message.command) < 2:
            await message.reply_text(
                "<emoji id=5019523782004441717>❌</emoji>mohon gunakan format\ncontoh : .simi query"
            )
        else:
            prs = await message.reply_text(f"<emoji id=5319230516929502602>🔍</emoji>menjawab....")
            a = message.text.split(' ', 1)[1]
            response = requests.get(f'https://api.botcahX.eu.org/api/search/simsimi?query={a}&apikey=Boyy')

            try:
                if "result" in response.json():
                    X = response.json()["result"]                  
                    await prs.edit(
                      f"<blockquote>{X}</blockquote>"
                    )
                else:
                    await message.reply_text("No 'results' key found in the response.")
            except KeyError:
                await message.reply_text("Error accessing the response.")
    except Exception as e:
        await message.reply_text(f"{e}")
