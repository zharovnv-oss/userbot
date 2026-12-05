import os
import asyncio
from telethon import TelegramClient, events
from telethon.sessions import StringSession

api_id = int(os.environ["TELEGRAM_API_ID"])
api_hash = os.environ["TELEGRAM_API_HASH"]
session_string = os.environ["SESSION_STRING"]

# Куда копировать ("me" = в твоё Избранное)
DESTINATION_CHAT = "me"

# ID пользователей, чьи сообщения НИКОГДА не копируем
IGNORED_USER_IDS = [1621749387, 8618335062]

pending_tasks = {}
client = TelegramClient(StringSession(session_string), api_id, api_hash)
my_id = None

async def wait_and_copy(chat_id):
    await asyncio.sleep(30)
    
    # Берем 1 самое последнее сообщение из чата
    async for msg in client.iter_messages(chat_id, limit=1):
        # Проверяем, что автор сообщения НЕ в черном списке
        if msg and msg.sender_id not in IGNORED_USER_IDS:
            await client.send_message(DESTINATION_CHAT, f"Скопировано из чата {chat_id}:")
            if msg.text or msg.media:
                await client.send_message(DESTINATION_CHAT, msg)
                
    pending_tasks.pop(chat_id, None)

# Слушаем вообще все входящие сообщения без ограничений по чатам
@client.on(events.NewMessage())
async def handler(event):
    chat_id = event.chat_id
    
    # Чтобы бот не зациклился, копируя свои же сообщения из Избранного по кругу
    if chat_id == my_id:
        return

    # Если таймер для этого чата уже запущен — сбрасываем и начинаем 30с заново
    if chat_id in pending_tasks:
        pending_tasks[chat_id].cancel()
        
    task = asyncio.create_task(wait_and_copy(chat_id))
    pending_tasks[chat_id] = task

async def main():
    global my_id
    await client.start()
    me = await client.get_me()
    my_id = me.id
    print(f"Юзербот запущен. Мой ID: {my_id}")
    await client.run_until_disconnected()

with client:
    client.loop.run_until_complete(main())
