from aiogram import Router, types
from aiogram.filters import Command

router = Router()

@router.message(Command("start"))
async def start_command(message: types.Message):
    chat_id = message.chat.id
    await message.answer(
        f"Добро пожаловать, вот ваш chat_id: {chat_id}"
    )
