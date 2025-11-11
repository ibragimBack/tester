from aiogram import Bot, Dispatcher, types

from core.config import settings


bot = Bot(token=settings.BOT_TOKEN)
dp = Dispatcher()

async def set_commands():
    await bot.set_my_commands([
        types.BotCommand(command="/start", description="Начало")
    ])
