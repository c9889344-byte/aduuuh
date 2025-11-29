import os
import subprocess
from hydrogram import Client, filters
import shutil
from hydrogram.types import Message
from Zohun.helpers import CMD, Tools

__MODULES__ = "Encode"
__HELP__ = """
<blockquote><b>Bantuan Untuk Encrypt JS</b>

Perintah:
<code>{0}enc</code> -> Balas file .js untuk dienkripsi.

Sumber: Menggunakan UglifyJS untuk enkripsi JavaScript.</blockquote></b>
"""

# Periksa apakah UglifyJS sudah terinstal
UGLIFYJS_AVAILABLE = shutil.which("uglifyjs") is not None

@CMD.UBOT("enc")
async def encrypt_js(client: Client, message: Message):
    if not UGLIFYJS_AVAILABLE:
        return await message.reply("❌ UglifyJS belum terinstal. Plugin ini tidak tersedia.")
    
    if not message.reply_to_message or not message.reply_to_message.document:
        return await message.reply("😠 Silakan balas file .js untuk dienkripsi.")

    file_info = message.reply_to_message.document
    file_name = file_info.file_name

    if not file_name.endswith('.js'):
        return await message.reply("❌ File harus berekstensi .js!")

    # Mengunduh file dari Telegram
    msg = await message.reply("! Mengunduh file...")
    file_path = await client.download_media(message.reply_to_message.document)

    await msg.edit("! Memproses encrypt hard code...")

    # Buat nama file hasil enkripsi
    encrypted_file_path = f"./encrypted_{file_name}"

    # Jalankan UglifyJS untuk obfuscation
    try:
        subprocess.run(["uglifyjs", file_path, "-o", encrypted_file_path, "-c", "-m"], check=True)

        await message.reply_document(
            encrypted_file_path,
            caption="✅ **File berhasil dienkripsi!**\n🔒 @PyroUbot"
        )

    except subprocess.CalledProcessError:
        await msg.edit("❌ Gagal mengenkripsi file!")

    # Hapus file sementara
    os.remove(file_path)
    os.remove(encrypted_file_path)
