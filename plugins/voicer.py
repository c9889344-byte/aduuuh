import os
import subprocess
import gtts
import speech_recognition as sr
from config import GROQ_API_KEY
from Zohun.helpers import CMD, Emoji, Tools

__MODULES__ = "Voice"
__HELP__ = """<blockquote>Command Help **Voice**</blockquote>

<blockquote>**Send text to voice**</blockquote>
    **You can convert text to voice**
        `{0}tts` (text/reply text)

<blockquote>**Get text from voice**</blockquote>
    **You can convert text from voice**
        `{0}stt` (reply audio)

<blockquote>**Extract instruments**</blockquote>
    **You can extract instruments from media**
        `{0}vremover` (reply audio)

<b>   {1}</b>
"""


@CMD.UBOT("vremover")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    return await message.reply(f"{em.gagal}**Voice remover API is not available.**")


@CMD.UBOT("tts")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    text = client.get_text(message)
    if not text:
        return await message.reply(f"{em.gagal}**Please provide text to convert to voice.**")
    try:
        tts = gtts.gTTS(text=text, lang="id", slow=False)
        file_path = "tts_output.mp3"
        tts.save(file_path)
        await client.send_audio(message.chat.id, file_path, caption="Generated Audio")
        os.remove(file_path)
    except Exception as e:
        await message.reply(f"{em.gagal}**Error: {str(e)}**")


@CMD.UBOT("stt")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    if not message.reply_to_message or not message.reply_to_message.audio:
        return await message.reply(f"{em.gagal}**Please reply to an audio message.**")
    try:
        audio_file = await client.download_media(message.reply_to_message)
        recognizer = sr.Recognizer()
        with sr.AudioFile(audio_file) as source:
            audio = recognizer.record(source)
        text = recognizer.recognize_google(audio, language="id-ID")
        await message.reply(f"**Transcribed text:**\n{text}")
        os.remove(audio_file)
    except Exception as e:
        await message.reply(f"{em.gagal}**Error: {str(e)}**")
