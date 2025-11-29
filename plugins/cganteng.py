import asyncio
import random

from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "Cek Ganteng"
__HELP__ = """**「 BANTUAN UNTUK MODULE CEK GANTENG 」**

𖠇➛ **PERINTAH: .cekganteng**
𖠇➛ **PENJELAsAN: UNTUK MELIHAT GANTENG NAMA ORANG**"""


@CMD.UBOT("cekganteng")
async def cekkhodam(client, message):
    try:
        nama = message.text.split(" ", 1)[1] if len(message.text.split()) > 1 else None
        if not nama:
            await message.edit("NAMANYA MANA")
            return

        def pick_random(options):
            return random.choice(options)

        hasil = f"""
 <b>𖤐 HAsIL CEK GANTENG:</b>
+-----------------------
+ -NAMA : {nama}
+ -GANTENG : {pick_random(['KAYA KTL', 'DIKIT', 'BANYAK', 'sETENGAH', 'sEPERAPAT', 'sE TETE'])}
+ -NGERI BET JIR
+------------------------
  **NEXT CEK GANTENG sIAPA LAGI.**       
      """
        await message.edit(hasil)
    except BaseException:
        pass
