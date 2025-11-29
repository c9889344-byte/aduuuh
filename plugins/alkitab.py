import aiohttp
import requests
from bs4 import BeautifulSoup
from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "Alkitab"
__HELP__ = """
<b>[ BANTUAN UNTUK ALKITAB ]<b>

<blockquote><b>* perintah :
- <code>{0}alkitab</code>
  kejadian Untuk Search Ayat Alkitab.</b></blockquote>
"""

@CMD.UBOT("alkitab")
async def search_alkitab(client, message):
    teXt = message.text.split(" ", 1)[1] if len(message.text.split(" ")) > 1 else None
    if not teXt:
        await message.reply("<b>uhm.. teksnya mana?</b>\n<blockquote><b>contoh: .alkitab kejadian</b></blockquote>")
        return

    url = f"https://alkitab.me/search?q={teXt}"
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; LinuX X86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/55.0.2883.87 Safari/537.36"
    }
    
    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, 'html.parser')
    
    result = []
    for div in soup.find_all('div', class_='vw'):
        p_tag = div.find('p')
        if p_tag:
            teks = p_tag.get_teXt(strip=True)
            link = div.find('a')['href']
            title = div.find('a').get_teXt(strip=True)
            result.append({'teks': teks, 'link': link, 'title': title})

    caption = "--------".join(
        f"""
<blockquote><b>{v['title']}
{v['teks']}</b></blockquote>
""" for v in result)
    
    await message.reply(caption if caption else "Tidak ada hasil yang ditemukan.")
