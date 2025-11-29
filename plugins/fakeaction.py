from asyncio import sleep
from hydrogram import enums, filters
from hydrogram.raw import functions
from hydrogram.types import Message
from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "Fake Act"
__HELP__ = """
<b>BANTUAN UNTUK ғAKE ACTION</b>

<blockquote>* perintah :
- <code>{0}ftyping</code> detik
⊶ Menampilkan pengetikan palsu dalam obrolan.

- <code>{0}fgame</code> detik 
⊶ Menampilkan sedang bermain game palsu dalam obrolan.

- <code>{0}faudio</code> detik 
⊶ Menampilkan tindakan merekam suara palsu dalam obrolan.

- <code>{0}fvideo</code> detik 
⊶ Menampilkan tindakan merekam video palsu dalam obrolan.

- <code>{0}fround</code> detik 
⊶ Menampilkan tindakan merekam video note palsu dalam obrolan.

- <code>{0}fphoto</code> detik 
⊶ Menampilkan tindakan mengirim foto palsu dalam obrolan.

- <code>{0}fsticker</code> detik 
⊶ Menampilkan tindakan memilih sticker palsu dalam obrolan.

- <code>{0}fcontact</code> detik 
⊶ Menampilkan tindakan membagikan kontak palsu dalam obrolan

- <code>{0}flocation</code> detik 
⊶ Menampilkan tindakan membagikan lokasi palsu dalam obrolan.

- <code>{0}fdocument</code> detik 
⊶ Menampilkan tindakan mengirim dokumen palsu dalam obrolan.

- <code>{0}fscreenshot</code> detik 
⊶ Menampilkan tindakan screenshot palsu (Gunakan di Obrolan Pribadi).

- <code>{0}fstop</code> detik 
⊶ Menghentikan semua tindakan palsu dalam obrolan.</blockquote>
"""

actions = {
    "ftyping": enums.ChatAction.TYPING,
    "fvideo": enums.ChatAction.RECORD_VIDEO,
    "faudio": enums.ChatAction.RECORD_AUDIO,
    "fround": enums.ChatAction.RECORD_VIDEO_NOTE,
    "fphoto": enums.ChatAction.UPLOAD_PHOTO,
    "fsticker": enums.ChatAction.CHOOSE_STICKER,
    "fdocument": enums.ChatAction.UPLOAD_DOCUMENT,
    "flocation": enums.ChatAction.FIND_LOCATION,
    "fgame": enums.ChatAction.PLAYING,
    "fcontact": enums.ChatAction.CHOOSE_CONTACT,
    "fstop": enums.ChatAction.CANCEL,
}


async def send_fake_action(client, message: Message, action):
    try:
        sec = int(message.command[1]) if len(message.command) > 1 else None
        if sec and sec > 60:
            sec = 60
    except ValueError:
        sec = None

    await message.delete()

    if action == enums.ChatAction.CANCEL:
        return await client.send_chat_action(chat_id=message.chat.id, action=action)

    if sec:
        await client.send_chat_action(chat_id=message.chat.id, action=action)
        await sleep(sec)
    else:
        await client.send_chat_action(chat_id=message.chat.id, action=action)


@CMD.UBOT("ftyping")
async def fake_typing(client, message: Message):
    await send_fake_action(client, message, enums.ChatAction.TYPING)


@CMD.UBOT("fgame")
async def fake_game(client, message: Message):
    await send_fake_action(client, message, enums.ChatAction.PLAYING)


@CMD.UBOT("faudio")
async def fake_audio(client, message: Message):
    await send_fake_action(client, message, enums.ChatAction.RECORD_AUDIO)


@CMD.UBOT("fvideo")
async def fake_video(client, message: Message):
    await send_fake_action(client, message, enums.ChatAction.RECORD_VIDEO)


@CMD.UBOT("fround")
async def fake_round(client, message: Message):
    await send_fake_action(client, message, enums.ChatAction.RECORD_VIDEO_NOTE)


@CMD.UBOT("fphoto")
async def fake_photo(client, message: Message):
    await send_fake_action(client, message, enums.ChatAction.UPLOAD_PHOTO)


@CMD.UBOT("fsticker")
async def fake_sticker(client, message: Message):
    await send_fake_action(client, message, enums.ChatAction.CHOOSE_STICKER)


@CMD.UBOT("fcontact")
async def fake_contact(client, message: Message):
    await send_fake_action(client, message, enums.ChatAction.CHOOSE_CONTACT)


@CMD.UBOT("flocation")
async def fake_location(client, message: Message):
    await send_fake_action(client, message, enums.ChatAction.FIND_LOCATION)


@CMD.UBOT("fdocument")
async def fake_document(client, message: Message):
    await send_fake_action(client, message, enums.ChatAction.UPLOAD_DOCUMENT)


@CMD.UBOT("fstop")
async def fake_stop(client, message: Message):
    await send_fake_action(client, message, enums.ChatAction.CANCEL)


@CMD.UBOT("fscreenshot")
async def fake_screenshot(client, message: Message):
    try:
        jumlah = int(message.command[1]) if len(message.command) > 1 else 1
        if jumlah > 5:
            jumlah = 5
    except ValueError:
        jumlah = 1

    await message.delete()

    for _ in range(jumlah):
        await client.send(
            functions.messages.SendScreenshotNotification(
                peer=await client.resolve_peer(message.chat.id),
                reply_to_msg_id=0,
                random_id=client.rnd_id(),
            )
        )
        await sleep(0.1)
