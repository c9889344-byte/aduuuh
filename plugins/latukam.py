from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB
import random
import requests
from hydrogram.enums import ChatAction, ParseMode
from hydrogram import filters
from hydrogram.types import Message

__MODULES__ = "Latihan AI"
__HELP__ = """
<b>BANTUAN UNTUK LATUKAM AI</b>
<blockquote>* perintah :
- <code>{0}latukam</code> teXt
⊶ AI yang rada toXic.
"""

@CMD.UBOT("latukam")
async def chat_gpt(client, message):
    try:
        await client.send_chat_action(message.chat.id, ChatAction.TYPING)

        if len(message.command) < 2:
            await message.reply_text(
                "<emoji id=5019523782004441717>❌</emoji>mohon gunakan format\ncontoh : .latukam siapa kamu"
            )
        else:
            prs = await message.reply_text(f"<emoji id=6260400955498435049>🌎</emoji> latukam sedang mikir......")
            a = message.text.split(' ', 1)[1]
            response = requests.get(f'https://api.siputzX.my.id/api/ai/latukam?content={a}')

            try:
                if "data" in response.json():
                    X = response.json()["data"]                  
                    await prs.edit(
                      f"<blockquote>{X}</blockquote>"
                    )
                else:
                    await message.reply_text("No 'results' key found in the response.")
            except KeyError:
                await message.reply_text("Error accessing the response.")
    except Exception as e:
        await message.reply_text(f"{e}")
