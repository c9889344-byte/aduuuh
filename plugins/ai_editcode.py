import aiohttp
import asyncio

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "AI CodeEdit"
__HELP__ = """<blockquote>AI Code Editor</blockquote>

<blockquote>**Edit Code with AI**</blockquote>
    **Reply ke code untuk edit dengan AI**
        `{0}editcode <instruksi>`

<b>   {1}</b>
"""

@CMD.UBOT("editcode")
async def edit_code(client, message):
    em = Emoji(client)
    await em.get()
    
    if not message.reply_to_message:
        return await message.reply(f"{em.gagal}<b>Reply ke kode terlebih dahulu</b>")
    
    if len(message.command) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .editcode <instruksi></b>")
    
    instruction = " ".join(message.command[1:])
    proses = await message.reply(f"{em.proses}<b>Editing code with AI...</b>")
    
    try:
        # Get code from reply
        code = None
        
        if message.reply_to_message.text:
            code = message.reply_to_message.text
        elif message.reply_to_message.document:
            doc = message.reply_to_message.document
            if doc.mime_type == "application/javascript" or doc.file_name.endswith(".js"):
                doc_file = await client.download_media(doc)
                with open(doc_file, "r") as f:
                    code = f.read()
        
        if not code:
            return await proses.edit(f"{em.gagal}<b>No valid code found</b>")
        
        prompt = f"""Ganti kode ini sesuai instruksi. Jangan kasih penjelasan, langsung code aja.

Instruksi: {instruction}

Kode:
{code}"""
        
        async with aiohttp.ClientSession() as session:
            async with session.get(
                "https://api.fasturl.link/aillm/gpt-4o",
                params={"ask": prompt},
                timeout=aiohttp.ClientTimeout(total=30)
            ) as resp:
                if resp.status != 200:
                    return await proses.edit(f"{em.gagal}<b>API Error</b>")
                
                data = await resp.json()
                result = data.get("result", "").strip()
                
                if not result:
                    return await proses.edit(f"{em.gagal}<b>AI tidak merespon</b>")
                
                # Format result
                if "```" not in result:
                    result = f"```javascript\n{result}\n```"
                
                if len(result) > 4000:
                    for i in range(0, len(result), 4000):
                        await message.reply(result[i:i+4000])
                else:
                    await message.reply(result)
                
                await proses.delete()
    
    except asyncio.TimeoutError:
        await proses.edit(f"{em.gagal}<b>Request timeout</b>")
    except Exception as e:
        logger.error(f"EditCode error: {e}")
        await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
