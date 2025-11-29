import os
from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "TotalFitur"
__HELP__ = """<blockquote>Total Features Counter</blockquote>

<blockquote>**Total Fitur**</blockquote>
    **Lihat total plugins yang tersedia**
        `{0}totalfitur`

<b>   {1}</b>
"""

@CMD.UBOT("totalfitur")
async def total_fitur(client, message):
    em = Emoji(client)
    await em.get()
    
    try:
        plugins_path = "/home/runner/workspace/plugins"
        
        if not os.path.exists(plugins_path):
            return await message.reply(f"{em.gagal}<b>Plugin directory not found</b>")
        
        files = [f for f in os.listdir(plugins_path) if f.endswith('.py')]
        total = len(files)
        
        # Count lines of code
        total_lines = 0
        for f in files:
            try:
                with open(os.path.join(plugins_path, f), 'r') as file:
                    total_lines += len(file.readlines())
            except:
                pass
        
        result = f"""
{em.sukses}<b>📦 Total Features</b>

╭─────────────────────╮
├ Plugins: {total}
├ Lines of Code: {total_lines}
├ Status: ✅ Active
└─────────────────────╯

<b>Bot Version:</b> Zohun UserBot
<b>Framework:</b> Hydrogram
"""
        
        await message.reply(result)
    
    except Exception as e:
        logger.error(f"Total fitur error: {e}")
        await message.reply(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
