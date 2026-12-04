import os
from telethon import TelegramClient, events
from telethon.sessions import StringSession

api_id = int(os.environ["TELEGRAM_API_ID"])
api_hash = os.environ["TELEGRAM_API_HASH"]
session_string = os.environ["SESSION_STRING"]

client = TelegramClient(StringSession(session_string), api_id, api_hash)


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.ping$"))
async def ping_handler(event):
    await event.edit("Pong! Юзербот работает на Bothost.")


async def main():
    await client.start()
    me = await client.get_me()
    print(f"Userbot запущен: {me.username or me.id}")
    await client.run_until_disconnected()


with client:
    client.loop.run_until_complete(main())
