import asyncio
import os
import re
import sys

from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.sessions import StringSession

load_dotenv()

async def main():
    async with TelegramClient(
        StringSession(sys.argv[1]), int(os.environ["TG_API_ID"]), os.environ["TG_API_HASH"]
    ) as c:
        for m in await c.get_messages(777000, limit=6):
            hit = re.search(r"\b(\d{5})\b", m.text or "")
            if hit:
                print("CODE:", hit.group(1))
                return
        print("no code yet")

asyncio.run(main())