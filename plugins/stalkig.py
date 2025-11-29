import requests
import wget
import os
from hydrogram import Client
from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "Stalk IG"
__HELP__ = """
<blockquote><b>『 STALKIG 』</b>

  <b>➢ PERINTAH:</b> <code>{0}stalkig</code> 
   <i>penjelasan:</b> untuk stalking instagram menggunakan username</i></blockquote>
"""

@CMD.UBOT("stalkig")
async def stalkig(client, message):
    ggl = await EMO.GAGAL(client)
    sks = await EMO.BERHASIL(client)
    prs = await EMO.PROSES(client)
    
    jalan = await message.reply(f"{prs} Processing...")
    
    if len(message.command) != 2:
        return await jalan.edit(f"{ggl} Please use the command `stalkig` followed by the Instagram username.")
    
    username = message.command[1]
    chat_id = message.chat.id
    url = f"https://api.botcahX.eu.org/api/stalk/ig?apikey=Boyy&username={username}"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            hasil = data['result']
            username = hasil['username']
            fullName = hasil['fullName']
            followers = hasil['followers']
            following = hasil['following']
            postsCount = hasil['postsCount']
            photoUrl = hasil['photoUrl']
            bio = hasil['bio']
            caption = f"""
<b><emoji id=5841235769728962577>⭐</emoji>Username: <code>{username}</code></b>
<b><emoji id=5843952899184398024>⭐</emoji>Full Name: <code>{fullName}</code></b>
<b><emoji id=5841243255856960314>⭐</emoji>Followers: <code>{followers}</code></b>
<b><emoji id=5352566966454330504>⭐</emoji>Following: <code>{following}</code></b>
<b><emoji id=5841243255856960314>⭐</emoji>Posts: <code>{postsCount}</code></b>
<b><emoji id=5353036831581544549>⭐</emoji>Bio: <code>{bio}</code></b>

<blockquote><b>-- USERBOT 15K/BULAN BY @ZohunUserr_bot --</blockquote></b>
"""
            photo_path = wget.download(photoUrl)
            await client.send_photo(chat_id, caption=caption, photo=photo_path)
            if os.path.eXists(photo_path):
                os.remove(photo_path)
            
            await jalan.delete()
        else:
            await jalan.edit(f"{ggl} No 'result' key found in the response.")
    
    except requests.exceptions.RequestException as e:
        await jalan.edit(f"{ggl} Request failed: {e}")
    
    except Exception as e:
        await jalan.edit(f"{ggl} An error occurred: {e}")
