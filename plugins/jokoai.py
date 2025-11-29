from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB
import random
import requests
from hydrogram.enums import ChatAction, ParseMode
from hydrogram import filters
from hydrogram.types import Message

__MODULES__ = "Joko Ai"
__HELP__ = """
<blockquote><b>Bantuan Untuk joko-ai

perintah : <code>{0}joko</code>
    Ai unik yang berbahasa jawa</b></blockquote>
"""


@CMD.UBOT("joko")
async def Boysz_gpt(client, message):
    try:
        await client.send_chat_action(message.chat.id, ChatAction.TYPING)

        if len(message.command) < 2:
            await message.reply_text(
                "<emoji id=5019523782004441717>❌</emoji>mohon gunakan format\ncontoh : .joko query"
            )
        else:
            prs = await message.reply_text(f"<emoji id=5319230516929502602>🔍</emoji>proccesing zohun....")
            a = message.text.split(' ', 1)[1]
            response = requests.get(f'https://api.siputzX.my.id/api/ai/joko?content={a}')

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

@CMD.BOT("joko")
async def Boysz_gpt(client, message):
    try:
        await client.send_chat_action(message.chat.id, ChatAction.TYPING)

        if len(message.command) < 2:
            await message.reply_text(
                "<emoji id=5019523782004441717>❌</emoji>mohon gunakan format\ncontoh : .joko query"
            )
        else:
            prs = await message.reply_text(f"<emoji id=5319230516929502602>🔍</emoji>proccesing zohun....")
            a = message.text.split(' ', 1)[1]
            response = requests.get(f'https://api.siputzX.my.id/api/ai/joko?content={a}')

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
