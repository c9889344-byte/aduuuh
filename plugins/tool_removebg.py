import aiohttp
import asyncio

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "RemoveBG"
__HELP__ = """<blockquote>Remove Image Background</blockquote>

<blockquote>**Remove Background**</blockquote>
    **Reply ke foto untuk hapus background**
        `{0}removebg`
        `{0}rbg`

<b>   {1}</b>
"""

@CMD.UBOT(["removebg", "rbg"])
async def remove_background(client, message):
    em = Emoji(client)
    await em.get()
    
    if not message.reply_to_message or not message.reply_to_message.photo:
        return await message.reply(
            f"{em.gagal}<b>Reply ke foto untuk menghapus background</b>"
        )
    
    proses = await message.reply(f"{em.proses}<b>Processing image...</b>")
    
    try:
        # Download photo
        photo_file = await client.download_media(message.reply_to_message.photo.file_id)
        
        with open(photo_file, "rb") as f:
            image_data = f.read()
        
        async with aiohttp.ClientSession() as session:
            # Upload to catbox first
            form_data = aiohttp.FormData()
            form_data.add_field('reqtype', 'fileupload')
            form_data.add_field('fileToUpload', image_data, filename='image.jpg')
            
            async with session.post(
                "https://catbox.moe/user/api.php",
                data=form_data,
                timeout=aiohttp.ClientTimeout(total=30)
            ) as resp:
                if resp.status != 200:
                    return await proses.edit(f"{em.gagal}<b>Upload failed</b>")
                
                catbox_url = await resp.text()
            
            # Remove background
            async with session.get(
                "https://api-simplebot.vercel.app/imagecreator/removebg",
                params={
                    "apikey": "free",
                    "url": catbox_url
                },
                timeout=aiohttp.ClientTimeout(total=30)
            ) as resp:
                if resp.status != 200:
                    return await proses.edit(f"{em.gagal}<b>API Error</b>")
                
                try:
                    result = await resp.json()
                    image_url = result.get("result")
                except:
                    image_url = None
                
                if not image_url:
                    return await proses.edit(f"{em.gagal}<b>Failed to remove background</b>")
                
                await message.reply_photo(
                    image_url,
                    caption=f"{em.sukses}<b>Background Removed!</b>"
                )
                await proses.delete()
    
    except asyncio.TimeoutError:
        await proses.edit(f"{em.gagal}<b>Request timeout</b>")
    except Exception as e:
        logger.error(f"RemoveBG error: {e}")
        await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
