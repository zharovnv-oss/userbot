import os
from telethon import TelegramClient, events
from telethon.sessions import StringSession

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
STRING_SESSION = os.environ["STRING_SESSION"]

client = TelegramClient(StringSession(STRING_SESSION), API_ID, API_HASH)


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.ping$"))
async def ping_handler(event):
    await event.edit("Pong! Юзербот работает.")


with client:
    print("Юзербот запущен")
    client.run_until_disconnected()
