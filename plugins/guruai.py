from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB
import random
import requests
from hydrogram.enums import ChatAction, ParseMode
from hydrogram import filters
from hydrogram.types import Message

__MODULES__ = "Guru AI"
__HELP__ = """
<blockquote><b>Bantuan Untuk Guru Ai

perintah : <code>{0}guruai</code>
    untuk bertanya tentang apa yang kamu tidak ketahui</b></blockquote>
"""

@CMD.UBOT("guruai")
async def chat_gpt(client, message):
    try:
        await client.send_chat_action(message.chat.id, ChatAction.TYPING)

        if len(message.command) < 2:
            await message.reply_text(
                "<blockquote><b><emoji id=5019523782004441717>❌</emoji>harus bertanya apa yang kamu tidak ketahui</b></blockquote>"
            )
        else:
            prs = await message.reply_text(f"<blockquote><b><emoji id=6050660020054398110>🤔</emoji>Oke tunggu sebentar murid²....</b></blockquote>")
            hai = message.text.split(' ', 1)[1]
            response = requests.get(f'https://fastrestapis.fasturl.cloud/aillm/degreeguru?ask={hai}')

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
      
