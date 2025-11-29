from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB
import random
import requests
from hydrogram.enums import ChatAction, ParseMode
from hydrogram import filters
from hydrogram.types import Message

__MODULES__ = "Cek Dana"
__HELP__ = """
<blockquote><b>Bantuan Untuk Check Username Dana

perintah : <code>{0}checkdana</code>
cek username dana dari nomor contoh <code>{0}checkdana</code> 085XXXX</b></blockquote>
"""

@CMD.UBOT("checkdana")
async def chat_gpt(client, message):
    try:
        await client.send_chat_action(message.chat.id, ChatAction.TYPING)

        if len(message.command) < 2:
            await message.reply_text(
                "<emoji id=5019523782004441717>❌</emoji>mohon gunakan format\ncontoh : .checkdana 085XXX"
            )
        else:
            prs = await message.reply_text(f"<emoji id=6226405134004389590>🔍</emoji>proccesing Zohun....")
            a = message.text.split(' ', 1)[1]
            response = requests.get(f'https://api.siputzX.my.id/api/check/dana?account_number={a}')

            try:
                if "data" in response.json():
                    X = response.json()["data"]                  
                    await prs.edit(
                      f"<blockquote>BERIKUT DATA DARI PAYMENT DANA           {X}</blockquote>"
                    )
                else:
                    await message.reply_text("No 'results' key found in the response.")
            except KeyError:
                await message.reply_text("Error accessing the response.")
    except Exception as e:
        await message.reply_text(f"{e}")
