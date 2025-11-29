import os
import datetime
import requests
from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "SS HP"
__HELP__ = """
<b>[ BANTUAN UNTUK ss WEB HP ]</b>

<blockquote><b>* PERINTAH :
- <code>{0}sshp</code> link

⌭ PENJELAsAN:
- untuk screenshot website hp</blockquote>
"""

def get_ssweb_image(url):
    api_url = "https://api.botcahX.eu.org/api/tools/sshp"
    params = {
        "url": url,
        "device": "desktop",
        "apikey": "Boyy"
    }
    try:
        response = requests.get(api_url, params=params)
        response.raise_for_status()

        if response.headers.get("Content-Type", "").startswith("image/"):
            return response.content
        else:
            return None
    except requests.exceptions.RequestException:
        return None

@CMD.UBOT("sshp")
async def screenshot_handler(client, message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        await message.reply_text("<b><i>MANA URL NYA PEA!</i></b>")
        return

    url = args[1].strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    await message.reply_text("<b><i>PROSES SCREENSHOT PAKAI HP..</i></b>")

    image_data = get_ssweb_image(url)
    if not image_data:
        await message.reply_text("<b><i>Gagal mengambil screenshot.</i></b>")
        return

    filepath = f"img2p.jpeg"
    with open(filepath, "wb") as file:
        file.write(image_data)

    await client.send_photo(message.chat.id, filepath, caption="**__Nih Gambarnya Sudah Di Screenshot Pakai hp.__**")
    os.remove(filepath)
    
