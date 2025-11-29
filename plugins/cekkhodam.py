import asyncio
import random

from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "Cek Khodam"
__HELP__ = """**「 BANTUAN UNTUK MODULE CEK KHODAM 」**

𖠇➛ **PERINTAH: .cekkhodam**
𖠇➛ **PENJELAsAN: UNTUK MELIHAT KHODAM NAMA ORANG**"""


@CMD.UBOT("cekkhodam")
async def cekkhodam(client, message):
    try:
        nama = message.text.split(" ", 1)[1] if len(message.text.split()) > 1 else None
        if not nama:
            await message.edit("NAMANYA MANA ANJENG🤓")
            return

        def pick_random(options):
            return random.choice(options)

        hasil = f"""
 <b>𖤐 HAsIL CEK KHODAM:</b>
+-----------------------
+ -NAMA : {nama}
+ -KHODAMNYA : {pick_random(['lonte gurun', 'dugong', 'macan yatim', 'buaya darat', 'kanjut terbang', 'kuda kayang', 'janda salto', 'lonte alas', 'jembut singa', 'gajah terbang', 'kuda cacat', 'jembut pink', 'sabun bolong'])}
+ -NGERI BET JIR KHODAMNYA
+------------------------
  **NEXT CEK KHODAMNYA sIAPA LAGI.**       
      """
        await message.edit(hasil)
    except BaseException:
        pass
