import random
from hydrogram import *
from hydrogram import Client, filters
from Zohun.helpers import CMD, Tools

__MODULES__ = "Cek Agama"
__HELP__ = """
<blockquote><b>Bantuan Untuk Cek Agama</b>

Perintah:
<code>{0}cekagama [nama]</code> -> DETEKSI AGAMA DARI NAMA  

Sumber: Random generator berdasarkan nama.</blockquote></b>
"""

AGAMA_LIST = [
    "HINDU","ATEIS (GAK PUNYA AGAMA","ISLAM","KRISTEN","BUDHA","KATOLIK","KRISTEN PROTESTAN","ISLAM KTP","KONGHUCU",
]

@CMD.UBOT("cekagama")
async def cek_agama(client, message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        return await message.reply_text("<blockquote><b>! Gunakan format: .cekagama [nama]</blockquote></b>")

    nama = args[1]
    agama = random.choice(AGAMA_LIST)
    hasil = f'''<blockquote><b>
    HASIL DETEKSI AGAMA DARI {nama}
    +-----------------------
    + NAMA : `{nama}`
    + AGAMA: `{agama}`
    + sELAMAT YA AGAMA NYA COCOK KOK
    +------------------------
    NOTE MAAF YA {nama} CUMA BECANDA KOK 😁
    
    </blockquote></b>'''
    await message.reply_text(hasil)