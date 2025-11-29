import requests
from hydrogram import Client, filters
from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "Fake Data"
__HELP__ = """
<b>BANTUAN UNTUK ғAKE DATA</b>
<blockquote>* perintah :
- <code>{0}fakedata</code>
⊶ untuk membuat fake data pribadi</blockquote>
"""
@CMD.UBOT("fakedata")
async def generate_fake_data(client, message):
    API_URL = "https://api.siputzX.my.id/api/tools/fake-data"
    params = {
        "type": "person",
        "count": 5
    }
    
    try:
        response = requests.get(API_URL, params=params)
        data = response.json()
        
        if data.get("status"):
            fake_list = data.get("data", [])
            result = "<blockquote>**Fake Profiles:**\n"
            
            for i, fake in enumerate(fake_list, start=1):
                result += f"\n**{i}.**\n"
                result += f"👤 **Name:** `{fake['name']}`\n"
                result += f"📧 **Email:** `{fake['email']}`\n"
                result += f"📞 **Phone:** `{fake['phone']}`\n"
                result += f"🎂 **Birth Date:** `{fake['birthDate']}`\n"
                result += f"⚧ **Gender:** `{fake['gender']}`</blockquote>\n"
            
            await message.reply_text(result)
        else:
            await message.reply_text("Gagal mengambil data Fake Data.")
    
    except Exception as e:
        await message.reply_text(f"Terjadi kesalahan: {e}")
                
