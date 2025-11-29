import random
from hydrogram.enums import MessagesFilter
from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "Bokep"
__HELP__ = """
<b>Bantuan Untuk Bokep</b>

<blockquote><b>perintah :
♛ <code>{0}bokep1</code>
卍 lagi nyari bokepnya bntr....

♛ <code>{0}bokep2</code>
卍 lagi nyari bokepnya bntr....

♛ <code>{0}bokep3</code>
卍 lagi nyari bokepnya bntr....
    
♛ <code>{0}bokep4</code>
卍 lagi nyari bokepnya bntr....
    
♛ <code>{0}bokep5</code>
卍 lagi nyari bokepnya bntr....</b></blockquote>
    
"""


@CMD.UBOT("bokep1")
async def video_asupan(client, message):
    prs = await EMO.PROSES(client)
    y = await message.reply_text(f"<blockquote><b>{prs}Cie Yang Mau Ngocok Nih....</b></blockquote>")
    try:
        asupannya = []
        async for asupan in client.search_messages(
            "@vvideo_viral", filter=MessagesFilter.VIDEO
        ):
            asupannya.append(asupan)
        video = random.choice(asupannya)
        await video.copy(message.chat.id, reply_to_message_id=message.id)
        await y.delete()
    except Exception as error:
        await y.edit(error)


@CMD.UBOT("bokep2")
async def video_asupan(client, message):
    prs = await EMO.PROSES(client)
    y = await message.reply_text(f"<blockquote><b>{prs}Cie Yang Mau Ngocok Nih....</b></blockquote>.")
    try:
        asupannya = []
        async for asupan in client.search_messages(
            "@asupan18tocrot", filter=MessagesFilter.VIDEO
        ):
            asupannya.append(asupan)
        video = random.choice(asupannya)
        await video.copy(message.chat.id, reply_to_message_id=message.id)
        await y.delete()
    except Exception as error:
        await y.edit(error)
        
@CMD.UBOT("bokep3")
async def video_asupan(client, message):
    prs = await EMO.PROSES(client)
    y = await message.reply_text(f"<blockquote><b>{prs}Cie Yang Mau Ngocok Nih....</b></blockquote>.")
    try:
        asupannya = []
        async for asupan in client.search_messages(
            "@asupan18tocrot", filter=MessagesFilter.VIDEO
        ):
            asupannya.append(asupan)
        video = random.choice(asupannya)
        await video.copy(message.chat.id, reply_to_message_id=message.id)
        await y.delete()
    except Exception as error:
        await y.edit(error)
      
@CMD.UBOT("bokep4")
async def video_asupan(client, message):
    prs = await EMO.PROSES(client)
    y = await message.reply_text(f"<blockquote><b>{prs}Cie Yang Mau Ngocok Nih....</b></blockquote>.")
    try:
        asupannya = []
        async for asupan in client.search_messages(
            "@asupan18tocrot", filter=MessagesFilter.VIDEO
        ):
            asupannya.append(asupan)
        video = random.choice(asupannya)
        await video.copy(message.chat.id, reply_to_message_id=message.id)
        await y.delete()
    except Exception as error:
        await y.edit(error)
        
@CMD.UBOT("bokep5")
async def video_asupan(client, message):
    prs = await EMO.PROSES(client)
    y = await message.reply_text(f"<blockquote><b>{prs}Cie Yang Mau Ngocok Nih....</b></blockquote>.")
    try:
        asupannya = []
        async for asupan in client.search_messages(
            "@asupan18tocrot", filter=MessagesFilter.VIDEO
        ):
            asupannya.append(asupan)
        video = random.choice(asupannya)
        await video.copy(message.chat.id, reply_to_message_id=message.id)
        await y.delete()
    except Exception as error:
        await y.edit(error)