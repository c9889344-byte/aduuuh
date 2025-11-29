import aiohttp
import asyncio

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "AI Logo Generator"
__HELP__ = """<blockquote>Logo Generator with AI</blockquote>

<blockquote>**Logo Commands**</blockquote>
    **Generate logo AI**
        `{0}ailogo brand|deskripsi|industri|gaya`

<b>   {1}</b>
"""

@CMD.UBOT("ailogo")
async def logo_generator(client, message):
    em = Emoji(client)
    await em.get()
    
    if len(message.command) < 2:
        return await message.reply(
            f"{em.gagal}<b>Format: .ailogo brand|deskripsi|industri|gaya</b>\n"
            f"Contoh: .ailogo Tech Corp|Modern & Tech|Technology|Minimalist"
        )
    
    params_text = " ".join(message.command[1:])
    params = [p.strip() for p in params_text.split("|")]
    
    if len(params) < 4:
        return await message.reply(
            f"{em.gagal}<b>Format: .ailogo brand|deskripsi|industri|gaya</b>"
        )
    
    brand, desc, industry, style = params[0], params[1], params[2], params[3]
    proses = await message.reply(f"{em.proses}<b>Generating logo for {brand}...</b>")
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                "https://fastrestapis.fasturl.cloud/aiimage/logogenerator",
                params={
                    "brandname": brand,
                    "prompt": desc,
                    "industry": industry,
                    "style": style
                },
                headers={"accept": "image/png"},
                timeout=aiohttp.ClientTimeout(total=60)
            ) as resp:
                if resp.status != 200:
                    return await proses.edit(f"{em.gagal}<b>API Error: {resp.status}</b>")
                
                image_data = await resp.read()
                
                if not image_data:
                    return await proses.edit(f"{em.gagal}<b>Failed to generate logo</b>")
                
                await message.reply_photo(
                    image_data,
                    caption=f"✅ <b>Logo: {brand}</b>\n📝 {desc}\n🏢 {industry}\n🎨 {style}"
                )
                await proses.delete()
    
    except asyncio.TimeoutError:
        await proses.edit(f"{em.gagal}<b>Request timeout (Generation too long)</b>")
    except Exception as e:
        logger.error(f"Logo generator error: {e}")
        await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
