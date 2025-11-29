import requests
from hydrogram import Client, filters
from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "Pasangan"
__HELP__ = """
<b>[ BANTUAN UNTUK KECOCOKAN PAsANGAN ]</b>

<blockquote><b>* PERINTAH :
- <code>{0}pasangan</code> nama1, nama2

⌭ PENJELAsAN:
- Meramal kecocokan pasangan</blockquote>
"""


@CMD.UBOT("pasangan")
async def cek_kecocokan(_, message):
    teXt = message.text[len(message.command[0]) + 2:].strip()

    if "," not in teXt:
        return await message.reply("**Gunakan format:**\n`.pasangan nama1, nama2`")

    nama1, nama2 = map(str.strip, teXt.split(",", 1))

    api_url = f"https://api.siputzX.my.id/api/primbon/kecocokan_nama_pasangan?nama1={nama1}&nama2={nama2}"
    
    try:
        response = requests.get(api_url)
        data = response.json()

        if data.get("status"):
            hasil = data["data"]
            teks = (
                "<blockquote>"
                f"<emoji id=6026321200597176575>🃏</emoji> **Kecocokan Nama Pasangan** <emoji id=6026321200597176575>🃏</emoji>\n"
                f"<emoji id=5204015897500469606>😢</emoji> **{hasil['nama_anda']}**\n <emoji id=5226859896539989141>😘</emoji> **{hasil['nama_pasangan']}**\n\n"
                f"<emoji id=5217466996337165348>👍</emoji> **Sisi Positif:**\n`{hasil['sisi_positif']}`\n\n"
                f"<emoji id=5436223772510142944>👎</emoji> **Sisi Negatif:**\n`{hasil['sisi_negatif']}`\n\n"
                f"<emoji id=5238039443008408242>💌</emoji> **Catatan:**\n_{hasil['catatan']}_"
                "</blockquote>"
            )
            await message.reply_photo(hasil["gambar"], caption=teks)
        else:
            await message.reply("! **Gagal mendapatkan data kecocokan.**")
    
    except Exception as e:
        await message.reply(f"❌ **Terjadi kesalahan:** `{e}`")
