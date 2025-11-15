import asyncio
import logging

from bot.config import bot, dp, set_commands
from bot.handler.start import router


async def main():
    await set_commands()
    dp.include_router(router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())

