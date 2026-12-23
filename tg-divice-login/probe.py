import asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession

API_ID = 33197063
API_HASH = "d61d1a05499e82e472a414560039aabe"

async def main():
    async with TelegramClient(StringSession(), API_ID, API_HASH) as c:
        print((await c.get_me()).first_name)

asyncio.run(main())