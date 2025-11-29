from hydrogram import Client, filters
from hydrogram import *
from Zohun.helpers import CMD, Tools

__MODULES__ = "Cari User"
__HELP__ = """
<blockquote><b>Bantuan Untuk Pencarian Username</b>

Perintah: <code>{0}cekuser</code> [username]
Penjelasan: untuk mencari username di berbagai platform sosial media</blockquote></b>
"""

@CMD.UBOT("cariuser")
async def cek_user_command(client, message):
    # Ambil argumen dari pesan
    args = message.text.split(maxsplit=1)

    if len(args) < 2:
        await message.reply_text(
            "<blockquote><b>! Gunakan format: cekuser [username]</b></blockquote>"
        )
        return

    username = args[1]
    platforms = {
        "🔹 GitHub": f"https://github.com/{username}",
        "🔹 Instagram": f"https://www.instagram.com/{username}",
        "🔹 Facebook": f"https://www.facebook.com/{username}",
        "🔹 Twitter/X": f"https://X.com/{username}",
        "🔹 TikTok": f"https://www.tiktok.com/@{username}",
        "🔹 Telegram": f"https://t.me/{username}"
    }

    result_teXt = f"🔍 **Hasil Pencarian untuk Username:** `{username}`\n\n"
    result_teXt += "\n".join([f"{platform}: [Klik disini]({link})" for platform, link in platforms.items()])

    await message.reply_text(result_teXt, disable_web_page_preview=True)