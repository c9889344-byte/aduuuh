from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB
import random
import requests
from hydrogram.enums import ChatAction, ParseMode
from hydrogram import filters
from hydrogram.types import Message

__MODULES__ = "Short Link"
__HELP__ = """
<b>[ BANTUAN UNTUK sHORT LINK ]</b>
<blockquote>* perintah :
- <code>{0}tinyurl</code> link
⊶ dapat memperpendek tautan url yang panjang

- <code>{0}bitly</code> link
⊶ dapat memperpendek tautan url yang panjang</blockquote>
"""


@CMD.UBOT("tinyurl")
async def chat_gpt(client, message):
    try:
        await client.send_chat_action(message.chat.id, ChatAction.TYPING)

        if len(message.command) < 2:
            await message.reply_text(
                "<emoji id=5019523782004441717>❌</emoji>mohon gunakan format\ncontoh : .tinyurl https://google.com"
            )
        else:
            prs = await message.reply_text(f"<emoji id=5071138963800982678>😎</emoji> Proses....")
            a = message.text.split(' ', 1)[1]
            response = requests.get(f'https://api.botcahX.eu.org/api/linkshort/tinyurl?link={a}&apikey=moire')

            try:
                if "result" in response.json():
                    X = response.json()["result"]                  
                    await prs.edit(
                      f"{X}"
                    )
                else:
                    await message.reply_text("No 'results' key found in the response.")
            except KeyError:
                await message.reply_text("Error accessing the response.")
    except Exception as e:
        await message.reply_text(f"{e}")


@CMD.UBOT("bitly")
async def chat_gpt(client, message):
    try:
        await client.send_chat_action(message.chat.id, ChatAction.TYPING)

        if len(message.command) < 2:
            await message.reply_text(
                "<emoji id=5019523782004441717>❌</emoji>mohon gunakan format\ncontoh : .bitly https://google.com"
            )
        else:
            prs = await message.reply_text(f"<emoji id=5071138963800982678>😎</emoji> Proses....")
            a = message.text.split(' ', 1)[1]
            response = requests.get(f'https://api.botcahX.eu.org/api/linkshort/bitly?link={a}&apikey=moire')

            try:
                if "result" in response.json():
                    X = response.json()["result"]                  
                    await prs.edit(
                      f"{X}"
                    )
                else:
                    await message.reply_text("No 'results' key found in the response.")
            except KeyError:
                await message.reply_text("Error accessing the response.")
    except Exception as e:
        await message.reply_text(f"{e}")
        
