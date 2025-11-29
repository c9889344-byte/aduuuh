import asyncio
import sys
import random

from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

# Import truth_and_dare_string safely
try:
    tod_module = sys.modules.get('plugins.truth_and_dare_string')
    if tod_module:
        tod = tod_module
    else:
        tod = None
except Exception:
    tod = None


@CMD.UBOT("apakah")
async def apakah(client, message):
    split_teXt = message.text.split(None, 1)
    if len(split_teXt) < 2:
        return await message.reply("Berikan saya pertanyaan 😐")
    cot = split_teXt[1]
    await message.reply(f"{random.choice(tod.AP)}")


@CMD.UBOT("kenapa")
async def kenapa(client, message):
    split_teXt = message.text.split(None, 1)
    if len(split_teXt) < 2:
        return await message.reply("Berikan saya pertanyaan 😐")
    cot = split_teXt[1]
    await message.reply(f"{random.choice(tod.KN)}")


@CMD.UBOT("bagaimana")
async def bagaimana(client, message):
    split_teXt = message.text.split(None, 1)
    if len(split_teXt) < 2:
        return await message.reply("Berikan saya pertanyaan 😐")
    cot = split_teXt[1]
    await message.reply(f"{random.choice(tod.BG)}")


@CMD.UBOT("dare")
async def dare(client, message):
    try:        
        await message.edit(f"{random.choice(tod.DARE)}")
    except BaseException:
        pass

@CMD.UBOT("truth")
async def truth(client, message):
    try:
        await message.edit(f"{random.choice(tod.TRUTH)}")
    except Exception:
        pass


__MODULES__ = "Truth or Dare"
__HELP__ = """
<b>[ BANTUAN UNTUK TRUTH & DARE ]</b>

<blockquote><b>* perintah :
- <code>{0}dare</code>
> coba aja

- <code>{0}truth</code>
> coba aja

- <code>{0}apakah</code>
> coba aja

- <code>{0}bagaimana</code>
> coba aja

- <code>{0}kenapa</code>
> coba aja</b></blockquote>
  """
