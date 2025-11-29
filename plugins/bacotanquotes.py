from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB
import random
import requests
from hydrogram.enums import ChatAction, ParseMode
from hydrogram import filters
from hydrogram.types import Message

__MODULES__ = "Bacotan"
__HELP__ = """
<b>Bantuan Untuk Bacotan<b>

<blockquote>* perintah :
- <code>{0}qjawa</code>
> Quotes Jawa

- <code>{0}qminang</code>
> Quotes Jawa

- <code>{0}qsunda</code>
> Quotes Jawa

- <code>{0}qbatak</code>
> Quotes Jawa

</blockquote>
"""

@CMD.UBOT("qjawa")
async def chat_gpt(client, message):
    try:
       prs = await message.reply_text(f"<emoji id=4943239162758169437>🤩</emoji> Menjawab....")
       response = requests.get(f'https://api.botcahX.eu.org/api/random/quotesjawa?apikey=moire')

       try:
          if "quotes" in response.json():
             X = response.json()["quotes"]                  
             await prs.edit(
                 f"<blockquote>{X}</blockquote>"
                 )

          else:
               await message.reply_text("No 'results' key found in the response.")
       except KeyError:
            await message.reply_text("Error accessing the response.")
    except Exception as e:
        await message.reply_text(f"{e}")

@CMD.UBOT("qminang")
async def chat_gpt(client, message):
    try:
       prs = await message.reply_text(f"<emoji id=4943239162758169437>🤩</emoji> Menjawab....")
       response = requests.get(f'https://api.botcahX.eu.org/api/random/minangkabau?apikey=moire')

       try:
          if "hasl" in response.json():
             X = response.json()["hasl"]                  
             await prs.edit(
                 f"<blockquote>{X}</blockquote>"
                 )

          else:
               await message.reply_text("No 'results' key found in the response.")
       except KeyError:
            await message.reply_text("Error accessing the response.")
    except Exception as e:
        await message.reply_text(f"{e}")

@CMD.UBOT("qsunda")
async def chat_gpt(client, message):
    try:
       prs = await message.reply_text(f"<emoji id=4943239162758169437>🤩</emoji> Menjawab....")
       response = requests.get(f'https://api.botcahX.eu.org/api/random/sunda?apikey=moire')

       try:
          if "hasl" in response.json():
             X = response.json()["hasl"]                  
             await prs.edit(
                 f"<blockquote>{X}</blockquote>"
                 )

          else:
               await message.reply_text("No 'results' key found in the response.")
       except KeyError:
            await message.reply_text("Error accessing the response.")
    except Exception as e:
        await message.reply_text(f"{e}")

@CMD.UBOT("qbatak")
async def chat_gpt(client, message):
    try:
       prs = await message.reply_text(f"<emoji id=4943239162758169437>🤩</emoji> Menjawab....")
       response = requests.get(f'https://api.botcahX.eu.org/api/random/batak?apikey=moire')

       try:
          if "hasl" in response.json():
             X = response.json()["hasl"]                  
             await prs.edit(
                 f"<blockquote>{X}</blockquote>"
                 )

          else:
               await message.reply_text("No 'results' key found in the response.")
       except KeyError:
            await message.reply_text("Error accessing the response.")
    except Exception as e:
        await message.reply_text(f"{e}")
