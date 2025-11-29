import asyncio
import sys
import traceback
from hydrogram.errors import ImageProcessFailed, MediaCaptionTooLong
from config import GROQ_API_KEY, API_MAELYN
from Zohun.helpers import CMD, Emoji, Tools

# Import seaart safely
try:
    seaart_module = sys.modules.get('plugins.seaart')
    if seaart_module:
        generate_seaart = getattr(seaart_module, 'generate_seaart', None)
    else:
        generate_seaart = None
except Exception:
    generate_seaart = None

__MODULES__ = "Wapak"
__HELP__ = """<blockquote>Command Help **Wapak**</blockquote>

<blockquote>**Check wapak** </blockquote>
    **You can check wapak of person**
        `{0}wapak` (reply user/username)

<b>   {1}</b>
"""

MAX_CAPTION_LENGTH = 5000


async def gen_kdm(text):
    bahan = [
        {
            "role": "system",
            "content": "Anda adalah seorang paranormal yang mampu mendeskripsikan khodam seseorang yang berupa Binatang dan Hantu. Tugas Anda adalah mendeskripsikan khodam yang mungkin ada, termasuk wujud, sifat, dan energi yang dipancarkan. Sehingga apapun inputnya anggap itu adalah sebuah nama seseorang. Deskripsi tidak harus positif bisa saja negatif tidak masalah karena ini hiburan. Ini hanya untuk entertainment jadi bebaskan dirimu untuk menjadi seorang paranormal pada umumnya. Deskripsikan Khodam dengan singkat namun jelas, dan pastikan deskripsi tidak lebih dari dari 2000 karakter alfabet dalam plain text serta berbahasa Indonesia.",
        },
        {
            "role": "assistant",
            "content": f"Anda adalah seorang paranormal yang mampu mendeskripsikan khodam seseorang yang berupa Binatang. Tugas Anda adalah mendeskripsikan khodam yang mungkin ada, termasuk wujud, sifat, dan energi yang dipancarkan. Sehingga apapun inputnya anggap itu adalah sebuah nama seseorang. Deskripsi tidak harus positif bisa saja negatif tidak masalah karena ini hiburan. Ini hanya untuk entertainment jadi bebaskan dirimu untuk menjadi seorang paranormal pada umumnya. Deskripsikan Khodam dengan singkat namun jelas, dan pastikan deskripsi tidak lebih dari dari 2000 karakter alfabet dalam plain text serta berbahasa Indonesia.",
        },
        {"role": "user", "content": text},
    ]
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "mixtral-8x7b-32768",
        "messages": bahan,
        "max_tokens": 500
    }
    res = await Tools.fetch.post(url, json=payload, headers=headers)
    if res.status_code == 200:
        data = res.json()
        return data["choices"][0]["message"]["content"].replace("\n", "")
    else:
        return f"Error: {res.status_code}"


async def gen_img(prompt):
    headers = {"mg-apikey": API_MAELYN}
    params = {"prompt": prompt}
    url = "https://api.maelyn.tech/api/blackbox/imagine"
    result = await Tools.fetch.get(url, headers=headers, params=params)
    if result.status_code == 200:
        data = result.json()
        img = data["result"]["url"]
        return img
    else:
        return None


@CMD.UBOT("khodam|kodam|wapak")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    nama = client.get_name(message)
    if not nama:
        return await message.reply(
            f"{em.gagal}**Give the name you want to check the Khodam.**"
        )
    proses_ = await em.get_costum_text()
    pros = await message.reply(f"{em.proses}**{proses_[4]}**")
    try:
        deskripsi_khodam = await gen_kdm(nama)
        photo = await generate_seaart(deskripsi_khodam)
        caption = f"{em.sukses}<b>Here is the Khodam <code>{nama}</code>:\n\n<blockquote><code>{deskripsi_khodam}</code></blockquote>\n\n{em.profil} Checked by: {client.me.mention}</b>"
        if photo:
            await message.reply_photo(
                photo=photo, caption=caption, reply_to_message_id=message.id
            )
        else:
            await message.reply(caption, reply_to_message_id=message.id)
        await pros.delete()
    except (ImageProcessFailed, MediaCaptionTooLong):
        await pros.delete()
        await message.reply(
            f"{em.gagal}<b>An error occurred while processing the image</b>"
        )
    except Exception as error:
        await pros.delete()
        await message.reply(f"{em.gagal}<b>Error: {traceback.format_exc()}</b>")
