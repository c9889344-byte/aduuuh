from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB
import random
import requests
from hydrogram.enums import ChatAction, ParseMode
from hydrogram import filters
from hydrogram.types import Message

__MODULES__ = "Asvir AI"
__HELP__ = """
<blockquote><b>✮ Bantuan Untuk Asisten Virtual ✮

perintah : <code>{0}asvir</code>
    ai bisa digunakan untuk:translate,memberikan saran,membuat teXt , contoh <code>{0}asvir</code> bahasa ingris nya 'siapa kamu' itu apa?</b></blockquote>
"""

@CMD.UBOT("asvir")
async def chat_gpt(client, message):
    try:
        await client.send_chat_action(message.chat.id, ChatAction.TYPING)

        if len(message.command) < 2:
            await message.reply_text(
                "<emoji id=5019523782004441717>❌</emoji>mohon gunakan format\ncontoh : .asvir bahasa ingris nya 'siapa kamu' itu apa?"
            )
        else:
            prs = await message.reply_text(f"<emoji id=4943239162758169437>🤩</emoji>Menjawab....")
            hai = message.text.split(' ', 1)[1]
            response = requests.get(f'https://vapis.my.id/api/llamav1?q={hai}')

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
      
