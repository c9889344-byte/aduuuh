import os
import requests
from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

# Masukkan API Key Anda di sini
API_KEY = "moire"  # Ganti dengan API key yang benar

__MODULES__ = "Ephoto 4"
__HELP__ = """
<b>[ BANTUAN UNTUK EPHOTO 4 ]<b>

<blockquote>* perintah :
- <code>{0}bn</code> teks
> membuat gambar dengan efek Blue Neon

- <code>{0}ns</code> teks
> membuat gambar dengan efek Night Stars.

- <code>{0}cloud</code> teks
> membuat gambar dengan efek Cloud.

- <code>{0}paper</code> teks
> membuat gambar dengan efek Papercut.

- <code>{0}horor</code> teks
> membuat gambar dengan efek Horor.

- <code>{0}pigcute</code> teks
> membuat gambar dengan efek Pig Cute.
</blockquote>

"""

def fetch_image(api_url, teXt):
    """
    Fungsi untuk mengambil gambar dari API
    """
    params = {"teXt": teXt, "apikey": API_KEY}
    try:
        response = requests.get(api_url, params=params)
        response.raise_for_status()

        if response.headers.get("Content-Type", "").startswith("image/"):
            return response.content
        else:
            print("Response bukan gambar:", response.text)  # Debugging
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching image: {e}")  # Debugging jika ada kesalahan
        return None

async def process_image_command(client, message, api_url, command_name):
    """
    Fungsi umum untuk menangani perintah pembuatan gambar
    """
    args = message.text.split(" ", 1)
    if len(args) < 2:
        await message.reply_text(f"<b><i>Gunakan perintah /{command_name} <teks> untuk membuat gambar.</i></b>")
        return

    request_teXt = args[1]
    await message.reply_text("<b><i>Sedang memproses, mohon tunggu...</i></b>")

    image_content = fetch_image(api_url, request_teXt)
    if image_content:
        temp_file = f"{command_name}.jpg"
        with open(temp_file, "wb") as f:
            f.write(image_content)
        await message.reply_photo(photo=temp_file)
        os.remove(temp_file)
    else:
        await message.reply_text("Gagal membuat gambar. Coba lagi nanti.")

# Handler untuk setiap perintah
@CMD.UBOT("bn")
async def eraser_command(client, message):
    api_url = "https://api.botcahX.eu.org/api/ephoto/blueneon"
    await process_image_command(client, message, api_url, "blueneon")

@CMD.UBOT("ns")
async def papercut_command(client, message):
    api_url = "https://api.botcahX.eu.org/api/ephoto/nightstars"
    await process_image_command(client, message, api_url, "nightstars")
    
@CMD.UBOT("cloud")
async def papercut_command(client, message):
    api_url = "https://api.botcahX.eu.org/api/ephoto/cloud"
    await process_image_command(client, message, api_url, "cloud")

@CMD.UBOT("paper")
async def papercut_command(client, message):
    api_url = "https://api.botcahX.eu.org/api/ephoto/papercut"
    await process_image_command(client, message, api_url, "papercut")
    
@CMD.UBOT("horor")
async def papercut_command(client, message):
    api_url = "https://api.botcahX.eu.org/api/ephoto/horor"
    await process_image_command(client, message, api_url, "horor")
    
@CMD.UBOT("pigcute")
async def papercut_command(client, message):
    api_url = "https://api.botcahX.eu.org/api/ephoto/pig"
    await process_image_command(client, message, api_url, "pig")