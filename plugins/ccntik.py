import asyncio
import random

from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "Cek Cantik"
__HELP__ = """Bantuan Untuk Cek Cantik

𖠇➛ **PERINTAH: .cekcantik**
𖠇➛ **PENJELAsAN: UNTUK MELIHAT CANTIK NAMA ORANG**"""


@CMD.UBOT("cekcantik")
async def cekkhodam(client, message):
    try:
        nama = message.text.split(" ", 1)[1] if len(message.text.split()) > 1 else None
        if not nama:
            await message.edit("NAMANYA MANA")
            return

        def pick_random(options):
            return random.choice(options)

        hasil = f"""
 <b>𖤐 HAsIL CEK CANTIK:</b>
+-----------------------
+ -NAMA : {nama}
+ -CANTIK : {pick_random(['GA sEBERAPA', 'DIKIT', 'BANYAK', 'sETENGAH', 'sEPERAPAT', 'sE TETE'])}
+ -NGERI BET JIR
+------------------------
  **NEXT CEK sIAPA LAGI.**       
      """
        await message.edit(hasil)
    except BaseException:
        pass
