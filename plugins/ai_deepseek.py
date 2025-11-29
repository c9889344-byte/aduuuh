import aiohttp
import asyncio

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "AI DeepSeek"
__HELP__ = """<blockquote>DeepSeek AI Assistant</blockquote>

<blockquote>**DeepSeek Commands**</blockquote>
    **Tanya ke DeepSeek AI**
        `{0}deepseek <pertanyaan>`

<b>   {1}</b>
"""

@CMD.UBOT("deepseek")
async def deepseek_cmd(client, message):
    em = Emoji(client)
    await em.get()
    
    if len(message.command) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .deepseek <pertanyaan></b>")
    
    query = " ".join(message.command[1:])
    proses = await message.reply(f"{em.proses}<b>Thinking with DeepSeek...</b>")
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                "https://restapi-v2.simplebot.my.id/ai/deepseek",
                params={"text": query},
                timeout=aiohttp.ClientTimeout(total=30)
            ) as resp:
                if resp.status != 200:
                    return await proses.edit(f"{em.gagal}<b>API Error: {resp.status}</b>")
                
                data = await resp.json()
                
                if not data.get("status") or not data.get("result"):
                    return await proses.edit(f"{em.gagal}<b>DeepSeek tidak merespon</b>")
                
                result = data["result"]
                # Remove HTML tags
                import re
                result = re.sub(r'<[^>]+>', '', result).strip()
                
                if len(result) > 4000:
                    for i in range(0, len(result), 4000):
                        await message.reply(result[i:i+4000])
                else:
                    await message.reply(f"🤖 <b>DeepSeek Answer:</b>\n\n{result}")
                
                await proses.delete()
    
    except asyncio.TimeoutError:
        await proses.edit(f"{em.gagal}<b>Request timeout</b>")
    except Exception as e:
        logger.error(f"DeepSeek error: {e}")
        await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
