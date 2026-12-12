
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton
)
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

TOKEN = "ВАШ_ТОКЕН_БОТА"

bot = Bot(token=TOKEN)
dp = Dispatcher()


# Состояния бота
class SearchState(StatesGroup):
    waiting_for_query = State()


# Главное меню
def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Команды Linux")],
            [KeyboardButton(text="О боте")]
        ],
        resize_keyboard=True
    )


# Меню команд Linux
def linux_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Основные команды")],
            [KeyboardButton(text="Работа с файлами")],
            [KeyboardButton(text="Системные команды")],
            [KeyboardButton(text="Поиск команды")],
            [KeyboardButton(text="Назад")]
        ],
        resize_keyboard=True
    )


# Кнопка возврата
def back_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Назад")]
        ],
        resize_keyboard=True
    )


# Команда /start
@dp.message(Command("start"))
async def start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "👋 Добро пожаловать!\n\n"
        "Я Linux Bot — бот-помощник по командам Linux.\n"
        "Выберите нужный раздел:",
        reply_markup=main_menu()
    )


# Информация о боте
@dp.message(F.text == "О боте")
async def about(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "🤖 О боте\n\n"
        "Этот бот помогает изучать Linux.\n"
        "Здесь вы найдёте полезные команды "
        "для работы с операционной системой.",
        reply_markup=back_menu()
    )


# Раздел Linux
@dp.message(F.text == "Команды Linux")
async def linux_commands(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "🐧 Раздел «Команды Linux»\n\n"
        "Выберите категорию:",
        reply_markup=linux_menu()
    )


# Основные команды
@dp.message(F.text == "Основные команды")
async def basic_commands(message: Message):
    await message.answer(
        "📌 Основные команды Linux:\n\n"
        "/ pwd — текущая директория\n"
        "ls — список файлов\n"
        "cd — смена директории\n"
        "clear — очистка терминала\n"
        "whoami — имя пользователя\n"
        "date — текущая дата\n"
        "uname -a — информация о системе",
        reply_markup=linux_menu()
    )


# Работа с файлами
@dp.message(F.text == "Работа с файлами")
async def file_commands(message: Message):
    await message.answer(
        "📂 Работа с файлами:\n\n"
        "mkdir — создать папку\n"
        "touch — создать файл\n"
        "cp — копировать файл\n"
        "mv — переместить или переименовать\n"
        "rm — удалить файл\n"
        "cat — показать содержимое файла\n"
        "nano — открыть текстовый редактор",
        reply_markup=linux_menu()
    )


# Системные команды
@dp.message(F.text == "Системные команды")
async def system_commands(message: Message):
    await message.answer(
        "⚙️ Системные команды:\n\n"
        "top — процессы системы\n"
        "ps aux — список процессов\n"
        "df -h — свободное место на диске\n"
        "free -h — использование памяти\n"
        "uptime — время работы системы\n"
        "ip addr — сетевые интерфейсы\n"
        "systemctl status — состояние служб",
        reply_markup=linux_menu()
    )


# Начало поиска команды
@dp.message(F.text == "Поиск команды")
async def search_start(message: Message, state: FSMContext):
    await state.set_state(SearchState.waiting_for_query)
    await message.answer(
        "🔎 Напишите название команды или вопрос.\n\n"
        "Для отмены поиска отправьте /cancel.",
        reply_markup=back_menu()
    )


# Обработка поиска
@dp.message(SearchState.waiting_for_query)
async def search_command(message: Message, state: FSMContext):
    query = message.text.lower().strip()

    commands = {
        "ls": "ls — показывает список файлов и папок.",
        "pwd": "pwd — показывает текущую директорию.",
        "cd": "cd — позволяет перейти в другую директорию.",
        "mkdir": "mkdir — создаёт новую папку.",
        "touch": "touch — создаёт пустой файл.",
        "cp": "cp — копирует файлы и папки.",
        "mv": "mv — перемещает или переименовывает файлы.",
        "rm": "rm — удаляет файлы.",
        "cat": "cat — показывает содержимое файла.",
        "clear": "clear — очищает терминал.",
        "whoami": "whoami — показывает имя текущего пользователя.",
        "top": "top — показывает активные процессы.",
        "df": "df -h — показывает свободное место на диске.",
        "free": "free -h — показывает использование оперативной памяти."
    }

    result = commands.get(query)

    if result:
        await message.answer(
            "✅ Найдена команда:\n\n" + result,
            reply_markup=back_menu()
        )
    else:
        await message.answer(
            "❌ Команда не найдена.\n"
            "Попробуйте: ls, pwd, cd, mkdir, cp, mv, rm.",
            reply_markup=back_menu()
        )


# Команда отмены
@dp.message(Command("cancel"))
async def cancel(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "❌ Поиск отменён.\n"
        "Вы вернулись в главное меню.",
        reply_markup=main_menu()
    )


# Возврат в главное меню
@dp.message(F.text == "Назад")
async def go_back(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "🏠 Главное меню",
        reply_markup=main_menu()
    )


# Запуск бота
async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
