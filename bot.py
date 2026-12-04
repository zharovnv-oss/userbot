import asyncio
import os
from aiohttp import web
from telethon import TelegramClient, events
from telethon.sessions import StringSession

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
STRING_SESSION = os.environ["STRING_SESSION"]
PORT = int(os.environ.get("PORT", 8080))

client = TelegramClient(StringSession(STRING_SESSION), API_ID, API_HASH)


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.ping$"))
async def ping_handler(event):
    await event.edit("Pong! Юзербот работает.")


async def healthcheck(_request):
    return web.Response(text="OK")


async def start_web_server():
    app = web.Application()
    app.router.add_get("/", healthcheck)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", PORT)
    await site.start()


async def main():
    await start_web_server()
    await client.start()
    print("Юзербот запущен")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
