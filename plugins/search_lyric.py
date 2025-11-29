import aiohttp
import asyncio

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "SearchLyric"
__HELP__ = """<blockquote>Search Song Lyrics</blockquote>

<blockquote>**Lyric Commands**</blockquote>
    **Cari lirik lagu**
        `{0}lyrics <nama lagu>`

<b>   {1}</b>
"""

@CMD.UBOT("lyrics")
async def search_lyrics(client, message):
    em = Emoji(client)
    await em.get()
    
    if len(message.command) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .lyrics <nama lagu></b>")
    
    query = " ".join(message.command[1:])
    proses = await message.reply(f"{em.proses}<b>Mencari lirik: {query}</b>")
    
    try:
        async with aiohttp.ClientSession() as session:
            # Get lyrics
            async with session.get(
                "https://fastrestapis.fasturl.cloud/music/songlyrics-v1",
                params={"text": query},
                headers={"accept": "application/json"},
                timeout=aiohttp.ClientTimeout(total=15)
            ) as resp:
                if resp.status != 200:
                    return await proses.edit(f"{em.gagal}<b>API Error: {resp.status}</b>")
                
                data = await resp.json()
                info = data.get("result", {}).get("answer", {})
                
                if not info:
                    return await proses.edit(f"{em.gagal}<b>Lirik tidak ditemukan</b>")
                
                song = info.get("song", "Unknown")
                artist = info.get("artist", "Unknown")
                album = info.get("album", "Unknown")
                year = info.get("year_song_released", "N/A")
                lyrics = info.get("plain_lyrics", "Tidak tersedia")[:3000]
                album_art = info.get("album_artwork_url", "")
                
                # Send album art
                if album_art:
                    try:
                        await message.reply_photo(
                            album_art,
                            caption=f"🎶 <b>{song}</b> by <b>{artist}</b>\n📀 Album: {album} ({year})"
                        )
                    except:
                        pass
                
                # Send lyrics
                lyrics_msg = f"📝 <b>Lirik {song}</b>\n\n{lyrics}"
                if len(lyrics_msg) > 4000:
                    for i in range(0, len(lyrics_msg), 4000):
                        await message.reply(lyrics_msg[i:i+4000])
                else:
                    await message.reply(lyrics_msg)
                
                await proses.delete()
    
    except asyncio.TimeoutError:
        await proses.edit(f"{em.gagal}<b>Request timeout</b>")
    except Exception as e:
        logger.error(f"Lyric search error: {e}")
        await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
