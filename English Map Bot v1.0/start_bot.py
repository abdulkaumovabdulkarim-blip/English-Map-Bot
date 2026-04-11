# start_bot.py

import os
from dotenv import load_dotenv

load_dotenv()

import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import FSInputFile
from vocab import router as vocab_router

# LOCAL MODULES
from texts import TEXTS
from storage import (
    get_user_lang,
    set_user_lang,
    get_user_level,
    set_user_level,
    get_vocab_words,
    get_vocab_lists,
    clone_list_by_name
)
from test_logic import TestStates, start_test, process_answer
from test_logic import generate_test
import html

from vocab import (
    vocab_start,
    create_list,
    receive_list_name,
    show_lists,
    open_list,
    add_word,
    receive_words,
    choose_filter,
    set_mode,
    next_word,
    stop_learning,
    start_delete,
    receive_delete_number
)
from vocab import VocabStates
from db import init_db, add_review, get_latest_reviews

from quiz import router as quiz_router
from storage import get_profile_data, get_leaderboard_data
import urllib.parse
from aiogram.utils.keyboard import InlineKeyboardBuilder 
from aiogram.types import InlineKeyboardButton
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

import traceback
import pytz
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from storage import reset_all_points, get_all_users_with_lang

from storage import get_top_users, reset_all_points, get_all_users_with_lang
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from grammar import check_grammar_with_gemini # Импортируем твою функцию

from channel_posts import get_channel_quiz_kb
class GrammarStates(StatesGroup):
    waiting_for_text = State()
# -----------------------------
# BOT CONFIG
# -----------------------------
import os

from middlewares import SubscriptionMiddleware

BOT_TOKEN = os.getenv("BOT_TOKEN") 
bot = Bot(token=BOT_TOKEN)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

# 1. Сначала переменные
CHANNEL_ID = "@the_english_map"
CHANNEL_URL = "https://t.me/the_english_map"

# 2. Создаем "экземпляр" защиты
sub_middleware = SubscriptionMiddleware(bot, CHANNEL_ID, CHANNEL_URL)

# 3. Устанавливаем защиту на сообщения и кнопки
dp.message.middleware(sub_middleware)
dp.callback_query.middleware(sub_middleware)


from db import get_connection

def cleanup_empty_lists():
    try:
        conn = get_connection()
        cur = conn.cursor()
        # Проверяем, существует ли вообще таблица, прежде чем удалять
        cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='vocab_lists'")
        if cur.fetchone():
            cur.execute("DELETE FROM vocab_lists WHERE list_name IS NULL OR trim(list_name) = ''")
            conn.commit()
            print("✅ Очистка пустых списков выполнена")
        else:
            print("⚠️ Таблица vocab_lists еще не создана, пропускаю очистку")
        conn.close()
    except Exception as e:
        print(f"Ошибка при очистке (пропускаю): {e}")
# -----------------------------
# RESET POINT EACH MONTH
# ---------------------------------------------------------------------------------

# 1. Настройка часового пояса
tashkent_tz = pytz.timezone('Asia/Tashkent')

# 2. Создание планировщика (ТОЛЬКО ОДИН РАЗ)
scheduler = AsyncIOScheduler(timezone=tashkent_tz)

async def monthly_reset_job(bot_instance):
    # Лог для ТЕБЯ (это твое доказательство в консоли)
    print("\n🏆 [WINNERS LOG] ФОРМИРОВАНИЕ СПИСКА ПОБЕДИТЕЛЕЙ", flush=True)
    
    try:
        from storage import get_top_users, reset_all_points, get_all_users_with_lang
        
        # ШАГ 1: Берем топ-3 ДО обнуления
        top_users = get_top_users(3)
        
        # Печатаем в консоль подробности для тебя (чтобы ты знал, кому дарить подарки)
        for i, user in enumerate(top_users):
            print(f"Место {i+1}: ID {user[0]}, Имя {user[1]}, Баллы {user[2]}", flush=True)

        # ШАГ 2: Формируем текст для всех
        winners_text_parts = {"ru": "", "uz": "", "en": ""}
        if top_users and top_users[0][2] > 0: # Если баллы больше 0
            for lang in ["ru", "uz", "en"]:
                lines = []
                for i, user in enumerate(top_users):
                    medal = ["🥇", "🥈", "🥉"][i]
                    u_id, u_name, pts = user[0], user[1], user[2]
                    
                    # Делаем кликабельное имя
                    display_name = html.escape(u_name) if u_name else f"Player {u_id}"
                    mention = f'<a href="tg://user?id={u_id}">{display_name}</a>'
                    
                    line = f"{medal} {mention} — <b>{pts}</b>"
                    lines.append(line)
                winners_text_parts[lang] = "\n".join(lines)
        else:
            # Если никто не набрал баллов
            for lang in ["ru", "uz", "en"]:
                winners_text_parts[lang] = "В этом месяце победителей нет 🤷‍♂️"

        # ШАГ 3: Рассылка всем пользователям
        all_users = get_all_users_with_lang()
        for user_id, lang in all_users:
            current_lang = lang if lang in winners_text_parts else "en"
            # Твой шаблон сообщения, где есть {winners}
            template = TEXTS["new_season_notification"].get(current_lang, TEXTS["new_season_notification"]["en"])
            try:
                await bot_instance.send_message(user_id, template.format(winners=winners_text_parts[current_lang]), parse_mode="HTML")
            except: continue

        # ШАГ 4: И ТОЛЬКО ТЕПЕРЬ ОБНУЛЯЕМ
        reset_all_points()
        print("🧹 [LOG] База обнулена для нового сезона.", flush=True)

    except Exception as e:
        print(f"❌ Ошибка в планировщике: {e}", flush=True)

# ---------------------------------------------------------------------------------

# -------------------------------
# /start handler
# -------------------------------

@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    user_id = message.from_user.id
    full_name = message.from_user.full_name
    
    # 1. Регистрация пользователя
    from storage import register_user, register_or_get_user, add_points, clone_list_by_name
    register_user(user_id, full_name)
    await state.clear()
    
    # --- ЛОГИКА ПРОВЕРКИ АРГУМЕНТОВ (Deep Linking) ---
    args = message.text.split()
    
    if len(args) > 1:
        payload = args[1]
        
        # А. ЕСЛИ ЭТО ШЕРИНГ СПИСКА СЛОВ (share_Name)
        if payload.startswith("share_"):
            encoded_name = payload.replace("share_", "")
            list_name = encoded_name.replace("_", " ") # Возвращаем пробелы
            
            success = clone_list_by_name(list_name, user_id)
            
            lang = get_user_lang(user_id) or "en"
            if success:
                # Можно добавить этот текст в словарь TEXTS
                success_text = f"✅ <b>{list_name}</b> {TEXTS['vocab'].get('shared_success', {}).get(lang, 'added to your vocab!')}"
                await message.answer(success_text, parse_mode="HTML")
            else:
                await message.answer("❌ Error: List not found.")
            # Не делаем return, чтобы показать основное меню ниже

        # Б. ЕСЛИ ЭТО РЕФЕРАЛЬНАЯ ССЫЛКА (ID пригласившего)
        elif payload.isdigit():
            referrer_id = int(payload)
            if referrer_id != user_id:
                invited_by = register_or_get_user(user_id, referrer_id)
                
                if invited_by:
                    ref_lang = get_user_lang(invited_by) or "en"
                    try:
                        add_points(invited_by, 25)
                        notification = TEXTS["new_ref_notification"].get(ref_lang, "New friend joined!")
                        await bot.send_message(invited_by, notification)
                    except:
                        pass
    # -----------------------------------------------

    lang = get_user_lang(user_id) or "en"
    start_text = TEXTS.get("start", {}).get(lang, TEXTS.get("start", {}).get("en", "Welcome!"))

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📝 Start Test", callback_data="start_test")],
        [InlineKeyboardButton(text="✍️ Grammar Check", callback_data="check_grammar")],
        [InlineKeyboardButton(text="🌍 Change language", callback_data="open_language")]
    ])

    await message.answer(start_text, reply_markup=keyboard)

# -------------------------------
# /admin command
# -------------------------------

# 1. Твой ID (узнай его через @userinfobot)
ADMIN_IDS = [1684537703] 

# 2. Состояния для FSM
class AdminStates(StatesGroup):
    waiting_for_broadcast = State()
    add_q_text = State()
    add_q_options = State()
    add_q_correct = State()
    waiting_for_channel_post = State() 

# 3. Вход в админку
@dp.message(Command("admin"))
async def admin_menu(message: Message, state: FSMContext):
    await state.clear()
    if message.from_user.id not in ADMIN_IDS:
        return

    kb = [
        [KeyboardButton(text="➕ Добавить вопрос"), KeyboardButton(text="🚀 Пост в канал")], # Новая кнопка
        [KeyboardButton(text="📢 Рассылка"), KeyboardButton(text="📊 Статистика")],
        [KeyboardButton(text="🗑 Очистить вопросы")]
    ]
    keyboard = ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)
    await message.answer("🛠 **Панель администратора**", reply_markup=keyboard, parse_mode="Markdown")

# --- ЛОГИКА СТАТИСТИКИ ---
@dp.message(lambda m: m.text == "📊 Статистика")
async def show_stats(message: Message):
    if message.from_user.id not in ADMIN_IDS: return
    from storage import get_total_users_count
    count = get_total_users_count()
    await message.answer(f"📈 Всего пользователей в базе: **{count}**", parse_mode="Markdown")

# --- ЛОГИКА РАССЫЛКИ ---
@dp.message(lambda m: m.text == "📢 Рассылка")
async def start_broadcast(message: Message, state: FSMContext):
    if message.from_user.id not in ADMIN_IDS: return
    await message.answer("Введите текст для рассылки всем пользователям:")
    await state.set_state(AdminStates.waiting_for_broadcast)

@dp.message(AdminStates.waiting_for_broadcast)
async def perform_broadcast(message: Message, state: FSMContext):
    from storage import get_all_user_ids
    users = get_all_user_ids()
    text_to_send = message.text
    
    count = 0
    for user_id in users:
        try:
            await bot.send_message(user_id, text_to_send)
            count += 1
        except Exception:
            pass # Если заблокировал бота
            
    await message.answer(f"✅ Рассылка завершена! Получили: {count} чел.")
    await state.clear()

# --- ЛОГИКА ДОБАВЛЕНИЯ ВОПРОСА ---
@dp.message(lambda m: m.text == "➕ Добавить вопрос")
async def add_q_start(message: Message, state: FSMContext):
    if message.from_user.id not in ADMIN_IDS: return
    await message.answer("Введите текст вопроса:")
    await state.set_state(AdminStates.add_q_text)

@dp.message(AdminStates.add_q_text)
async def add_q_options(message: Message, state: FSMContext):
    await state.update_data(question=message.text)
    await message.answer("Введите 3 варианта через запятую (Пример: Apple, Pear, Banana):")
    await state.set_state(AdminStates.add_q_options)

@dp.message(AdminStates.add_q_options)
async def add_q_correct(message: Message, state: FSMContext):
    opts = [o.strip() for o in message.text.split(",")]
    if len(opts) != 3:
        await message.answer("Ошибка! Нужно ровно 3 варианта через запятую.")
        return
    await state.update_data(a=opts[0], b=opts[1], c=opts[2])
    await message.answer("Укажите правильный ответ (A, B или C):")
    await state.set_state(AdminStates.add_q_correct)

@dp.message(AdminStates.add_q_correct)
async def add_q_finish(message: Message, state: FSMContext):
    correct = message.text.upper().strip()
    if correct not in ["A", "B", "C"]:
        await message.answer("Только A, B или C!")
        return
    
    data = await state.get_data()
    from storage import add_daily_quiz
    add_daily_quiz(data['question'], data['a'], data['b'], data['c'], correct)
    
    await message.answer("✅ Вопрос добавлен в базу данных квизов!")
    await state.clear()

# Нажатие на кнопку
@dp.message(lambda m: m.text == "🚀 Пост в канал")
async def channel_post_start(message: Message, state: FSMContext):
    if message.from_user.id not in ADMIN_IDS: return
    await message.answer(
        "📝 **Создание квиза для канала**\n\n"
        "Введите данные в формате:\n"
        "`Вопрос | Вариант1 | Вариант2 | Вариант3 | Номер правильного (1, 2 или 3)`\n\n"
        "Пример:\n"
        "`Как переводится Apple? | Груша | Яблоко | Банан | 2`",
        parse_mode="Markdown"
    )
    await state.set_state(AdminStates.waiting_for_channel_post)

# Обработка ввода и отправка
@dp.message(AdminStates.waiting_for_channel_post)
async def channel_post_send(message: Message, state: FSMContext):
    try:
        # Разделяем текст по символу |
        parts = [p.strip() for p in message.text.split("|")]
        
        if len(parts) < 5:
            await message.answer("❌ Ошибка! Вы ввели мало данных. Нужно: Вопрос | Опция1 | Опция2 | Опция3 | Номер")
            return

        question = parts[0]
        options = [parts[1], parts[2], parts[3]]
        correct_idx = int(parts[4]) - 1 # Превращаем 1,2,3 в 0,1,2

        # Создаем инлайн-кнопки
        buttons = []
        for i, opt in enumerate(options):
            is_correct = "1" if i == correct_idx else "0"
            buttons.append([InlineKeyboardButton(text=opt, callback_data=f"quiz_ans:{is_correct}")])
        
        kb = InlineKeyboardMarkup(inline_keyboard=buttons)

        # ОТПРАВКА В КАНАЛ
        CHANNEL_ID = "@the_english_map" # ЗАМЕНИ НА СВОЙ ЮЗЕРНЕЙМ ИЛИ ID
        await bot.send_message(
            chat_id=CHANNEL_ID,
            text=f"{question}",
            reply_markup=kb,
            parse_mode="HTML"
        )

        await message.answer("✅ Пост успешно отправлен в канал!")
        await state.clear()

    except Exception as e:
        await message.answer(f"❌ Произошла ошибка: {e}\nУбедитесь, что бот — админ в канале!")

# --- ЛОГИКА УДАЛЕНИЯ ВОПРОСА ---
@dp.message(lambda m: m.text == "🗑 Очистить вопросы")
async def clear_quizzes(message: Message):
    if message.from_user.id not in ADMIN_IDS: return
    
    from storage import delete_all_quizzes
    delete_all_quizzes()
    await message.answer("💥 Все вопросы из базы Daily Quiz удалены. Теперь можно загружать новые!")

# ----------------------------------------------------------------------------------------------------

# ------------------------------ START TEST ---------------------------------

@dp.callback_query(F.data == "start_test")
async def begin_test(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    # Delete the "Language saved" message (with button)
    try:
        await callback.message.delete()
    except Exception:
        pass
    # Start test
    await callback.answer()
    await start_test(callback, state)

# ------------------------------ /ABOUT -----------------------------------
@dp.message(Command("about"))
async def about(message: Message, state: FSMContext):
    await state.clear()
    user_id = message.from_user.id
    lang = get_user_lang(user_id)
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    photo_path = os.path.join(current_dir, "english_map_logo.jpg")
    photo = FSInputFile(photo_path)

    # 1. Отправляем фото с основным текстом
    await message.answer_photo(
        photo=photo,
        caption=TEXTS["about"][lang],
        parse_mode="HTML"
    )

    # 2. Создаем клавиатуру для отзывов
    btns = TEXTS["feedback_buttons"]
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=btns["leave_public"][lang], callback_data="feedback_public"),
            InlineKeyboardButton(text=btns["leave_private"][lang], callback_data="feedback_private")
        ],
        [InlineKeyboardButton(text=btns["view_reviews"][lang], callback_data="view_all_reviews")]
    ])

    # 3. Отправляем приглашение к отзыву
    await message.answer(
        text=TEXTS["feedback_intro"][lang],
        reply_markup=keyboard,
        parse_mode="HTML"
    )

class Feedback(StatesGroup):
    waiting_for_public = State()  # Ожидание публичного отзыва
    waiting_for_private = State() # Ожидание сообщения админу

@dp.callback_query(F.data == "feedback_private")
async def start_private_feedback(callback: CallbackQuery, state: FSMContext):
    lang = get_user_lang(callback.from_user.id)
    
    prompt = {
        "ru": "✍️ Напишите ваше сообщение для владельца. Я передам его лично!",
        "uz": "✍️ Egasi uchun xabaringizni yozing. Men uni shaxsan yetkazaman!",
        "en": "✍️ Type your message for the owner. I will deliver it personally!"
    }
    
    await callback.message.answer(prompt.get(lang, prompt["en"]))
    await state.set_state(Feedback.waiting_for_private)
    await callback.answer()

ADMIN_ID = 1684537703  # Твой ID (возьми из логов, которые ты присылал)

@dp.message(Feedback.waiting_for_private)
async def forward_to_admin(message: Message, state: FSMContext):
    lang = get_user_lang(message.from_user.id)
    
    # 1. Отправляем сообщение ТЕБЕ (админу)
    admin_text = (
        f"📩 <b>Новое личное сообщение!</b>\n\n"
        f"От: {message.from_user.full_name} (@{message.from_user.username})\n"
        f"ID: <code>{message.from_user.id}</code>\n\n"
        f"Текст: {message.text}"
    )
    
    await bot.send_message(chat_id=ADMIN_ID, text=admin_text, parse_mode="HTML")

    # 2. Благодарим пользователя
    thanks = {
        "ru": "✅ Ваше сообщение отправлено владельцу! Спасибо.",
        "uz": "✅ Xabaringiz egasiga yuborildi! Rahmat.",
        "en": "✅ Your message has been sent to the owner! Thank you."
    }
    
    await message.answer(thanks.get(lang, thanks["en"]))
    
    # 3. Сбрасываем состояние (чтобы бот снова реагировал на команды)
    await state.clear()

@dp.callback_query(F.data == "feedback_public")
async def start_public_feedback(callback: CallbackQuery, state: FSMContext):
    lang = get_user_lang(callback.from_user.id)
    
    prompts = {
        "ru": "🌟 Напишите ваш отзыв о боте. Его увидят другие пользователи!",
        "uz": "🌟 Bot haqida fikringizni yozing. Uni boshqa foydalanuvchilar ham ko'rishadi!",
        "en": "🌟 Write your review about the bot. Other users will be able to see it!"
    }
    
    await callback.message.answer(prompts.get(lang, prompts["en"]))
    await state.set_state(Feedback.waiting_for_public) # Включаем состояние
    await callback.answer()

@dp.message(Feedback.waiting_for_public)
async def save_public_review(message: Message, state: FSMContext):
    lang = get_user_lang(message.from_user.id)
    user_name = message.from_user.full_name
    review_text = message.text

    # Используем твою синхронную функцию из db.py
    add_review(
        user_id=message.from_user.id,
        user_name=user_name,
        text=review_text
    )

    thanks = {
        "ru": "✅ Спасибо! Ваш отзыв опубликован.",
        "uz": "✅ Rahmat! Sizning fikringiz chop etildi.",
        "en": "✅ Thank you! Your review has been published."
    }
    
    await message.answer(thanks.get(lang, thanks["en"]))
    await state.clear()

@dp.callback_query(F.data == "view_all_reviews")
async def view_reviews(callback: CallbackQuery):
    lang = get_user_lang(callback.from_user.id)
    
    # Получаем данные через функцию из db.py
    rows = get_latest_reviews(limit=5)

    if not rows:
        empty_msg = {
            "ru": "Пока никто не оставил отзывов. Будьте первым!",
            "uz": "Hozircha hech qanday fikrlar yo'q. Birinchi bo'ling!",
            "en": "No reviews yet. Be the first one!"
        }
        await callback.answer(empty_msg.get(lang, empty_msg["en"]), show_alert=True)
        return

    # Собираем текст отзывов
    titles = {
        "en": "📜 <b>Latest Reviews:</b>\n\n",
        "ru": "📜 <b>Последние отзывы:</b>\n\n",
        "uz": "📜 <b>So'nggi fikrlar:</b>\n\n"
    }
    
    display_text = titles.get(lang, titles["en"])
    for row in rows:
        display_text += f"👤 <b>{row[0]}</b>: {row[1]}\n" + ("─" * 15) + "\n"

    await callback.message.answer(display_text, parse_mode="HTML")
    await callback.answer()


# ------------------------------ /PROFILE -----------------------------------

@dp.message(Command("profile"))
async def profile(message: Message, state: FSMContext):
    user_id = message.from_user.id
    full_name = message.from_user.full_name # Настоящее имя из Telegram
    
    # 1. Сохраняем/обновляем настоящее имя в базе данных
    from storage import update_user_name
    update_user_name(user_id, full_name)

    await state.clear()

    user = message.from_user
    user_id = int(user.id)
    lang = get_user_lang(user_id)

    # 1. Загружаем данные профиля и РЕЙТИНГА
    from storage import get_profile_data, get_leaderboard_data
    points, level, _ = get_profile_data(user_id) 
    top_3, user_rank = get_leaderboard_data(user_id) # Получаем ТОП-3 и место
    
    level_text = (
        TEXTS["profile_level_not_tested"][lang]
        if not level else level
    )

    # 2. Формируем строку ТОП-3
    medals = ["🥇", "🥈", "🥉"]
    top_list_lines = []
    you_text = TEXTS["profile_you"][lang]
    point_text = TEXTS["profile_point"][lang]
    for i, (top_id, top_pts) in enumerate(top_3):
        # Если в ТОПе сам пользователь — пишем "Вы", иначе — часть ID
        user_label = you_text if top_id == user_id else f"ID:{str(top_id)[:4]}***"
        top_list_lines.append(f"{medals[i]} {user_label}: <b>{top_pts} {point_text}</b>")
    
    top_text = "\n".join(top_list_lines) if top_list_lines else "—"

    # 3. Реферальная ссылка и Имя
    bot_info = await bot.get_me()
    ref_link = f"https://t.me/{bot_info.username}?start={user_id}"
    safe_name = html.escape(user.full_name or "User")
    mention_link = f'<a href="tg://user?id={user_id}">{safe_name}</a>'

    # 4. Словари
    lists = get_vocab_lists(user_id)
    if not lists:
        vocab_text = TEXTS["profile_vocab_empty"][lang]
    else:
        vocab_lines = []
        for list_name in lists:
            words = get_vocab_words(user_id, list_name)
            vocab_lines.append(f"• <b>{html.escape(list_name)}</b> ({len(words)})")
        vocab_text = f"{TEXTS['profile_vocab_title'][lang]}\n" + "\n".join(vocab_lines)

    # 5. Сборка итогового сообщения с блоком рейтинга
    text = (
        f"{TEXTS['profile_title'][lang]}\n"
        f"━━━━━━━━━━━━━━\n"
        f"🙋‍♂️ {TEXTS['profile_name'][lang]}: {mention_link}\n"
        f"🏆 {TEXTS['profile_points'][lang]}: <b>{points}</b> {TEXTS['season_info'][lang]}\n\n"
        f"📘 {TEXTS['profile_level'][lang]}: <b>{html.escape(str(level_text))}</b>\n"
        f"📊 {TEXTS['profile_rank_label'][lang]}: <b>#{user_rank}</b>\n\n" # Твое место
        f"⭐ <b>TOP 3:</b>\n{top_text}\n" # Список лидеров
        f"━━━━━━━━━━━━━━\n"
        f"{vocab_text}\n\n"
        f"{TEXTS['profile_footer'][lang]}"
    )

    # 6. Создаем кнопку "Поделиться"
    # Текст, который будет прикреплен к ссылке при пересылке
    share_msg = urllib.parse.quote(TEXTS["share_message"][lang])
    share_url = f"https://t.me/share/url?url={ref_link}&text={share_msg}"
    
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text=TEXTS["share_button"][lang], url=share_url))

    await message.answer(text, parse_mode="HTML")




# ------------------------------ /HELP --------------------------------------

@dp.message(Command("help"))
async def help_cmd(message: Message, state: FSMContext):
    await state.clear()

    user_id = int(message.from_user.id)
    lang = get_user_lang(user_id)

    await message.answer(TEXTS["help"][lang],parse_mode="HTML")




# ------------------------------ /LANGUAGE ----------------------------------

@dp.callback_query(F.data.startswith("lang_"))
async def set_language(callback: CallbackQuery):
    user_id = int(callback.from_user.id)
    lang = callback.data.split("_")[1]

    # 1. Сохраняем язык в базу
    set_user_lang(user_id, lang)

    # 2. Уведомляем пользователя (используем текст "language_updated")
    # Если в TEXTS нет ключа language_updated, используй "Language saved"
    msg_text = TEXTS.get("language_updated", {}).get(lang, "Language updated ✅")
    
    await callback.answer(msg_text) # Всплывающее окно
    await callback.message.edit_text(f"{msg_text}") # Меняем текст меню на подтверждение

async def send_language_menu(target, user_id: int):
    lang = get_user_lang(user_id)
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en")],
        [InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru")],
        [InlineKeyboardButton(text="🇺🇿 O‘zbek", callback_data="lang_uz")]
    ])
    
    choose_text = TEXTS.get("choose_language", {}).get(lang, "Choose language:")
    
    # target может быть message или callback.message
    await target.answer(choose_text, reply_markup=keyboard)

@dp.message(Command("language"))
async def language_command(message: Message, state: FSMContext):
    await state.clear()
    await send_language_menu(message, message.from_user.id)

@dp.callback_query(F.data == "open_language")
async def process_open_language(callback: CallbackQuery):
    # Вызываем уже готовую функцию меню языков
    await send_language_menu(callback.message, callback.from_user.id)
    # Отвечаем телеграму, чтобы убрать "часики" на кнопке
    await callback.answer()
# ------------------------------ /TEST --------------------------------------

@dp.message(Command("test"))
async def test_command(message: Message, state: FSMContext):
    await state.clear()

    await start_test(message, state)


# ------------------------------ ANSWERS -------------------------------------

@dp.callback_query(F.data.startswith("ans_"))
async def answer_handler(callback: CallbackQuery, state: FSMContext):
    """
    A single clean handler for processing all answer buttons.
    """
    current_state = await state.get_state()

    # If the user isn't in waiting_for_answer state, ignore the tap
    if current_state != TestStates.waiting_for_answer.state:
        await callback.answer()
        return

    from test_logic import process_answer
    await process_answer(callback, state)

#--------------------------------------------------------------------------------

from aiogram import F
from aiogram.types import CallbackQuery
from storage import get_user_lang

@dp.callback_query(F.data == "check_sub")
async def check_subscription_btn(callback: CallbackQuery):
    user_id = callback.from_user.id
    lang = get_user_lang(user_id) or "en"
    
    # 1. Повторно проверяем статус через API
    try:
        # Убедись, что CHANNEL_ID здесь такой же, как в Middleware
        member = await bot.get_chat_member(chat_id="@the_english_map", user_id=user_id)
        
        if member.status in ["member", "administrator", "creator"]:
            # 2. Если подписался — удаляем уведомление и радуем юзера
            await callback.message.delete()
            
            success_texts = {
                "ru": "✅ Подписка подтверждена! Теперь все функции доступны.",
                "uz": "✅ Obuna tasdiqlandi! Endi barcha funksiyalar mavjud.",
                "en": "✅ Subscription confirmed! All features are now available."
            }
            await callback.message.answer(success_texts.get(lang, success_texts["en"]))
        else:
            # 3. Если всё еще нет подписки — показываем уведомление (alert)
            fail_texts = {
                "ru": "❌ Вы еще не подписались на канал!",
                "uz": "❌ Siz hali kanalga a'zo bo'lmadingiz!",
                "en": "❌ You are still not subscribed!"
            }
            await callback.answer(fail_texts.get(lang, fail_texts["en"]), show_alert=True)
            
    except Exception as e:
        print(f"Error in check_sub handler: {e}")
        await callback.answer("⚠️ Error checking sub. Try again later.", show_alert=True)

# ------------------------------ VOCABULARY -------------------------------------

dp.include_router(vocab_router)
dp.include_router(quiz_router)
dp.message.register(vocab_start, Command("vocab"))

dp.callback_query.register(create_list, F.data == "vocab_create")
dp.callback_query.register(show_lists, F.data == "vocab_lists")
dp.callback_query.register(add_word, F.data == "vocab_add_word")
dp.callback_query.register(choose_filter, F.data == "vocab_start_learning")

dp.callback_query.register(set_mode, F.data.startswith("mode_"))
dp.callback_query.register(next_word, F.data == "vocab_next")
dp.callback_query.register(stop_learning, F.data == "vocab_stop")

dp.callback_query.register(open_list, F.data.startswith("open_") | F.data.startswith("page_"))

dp.message.register(receive_list_name, VocabStates.waiting_list_name)
dp.message.register(receive_words, VocabStates.adding_words)

dp.callback_query(start_delete, F.data == "vocab_delete")
dp.callback_query(receive_delete_number, F.data.startswith("delete_"))

# ------------------------------ GRAMMAR -------------------------------------

# Хендлер для команды /grammar
@dp.message(Command("grammar"))
async def cmd_grammar(message: Message, state: FSMContext):
    user_id = message.from_user.id
    lang = get_user_lang(user_id) or "en"
    
    # Берем тот же текст, что и для кнопки
    msg_text = TEXTS["grammar_menu"].get(lang, TEXTS["grammar_menu"]["en"])
    
    await message.answer(msg_text)
    await state.set_state(GrammarStates.waiting_for_text)

@dp.callback_query(F.data == "check_grammar")
async def grammar_start(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    lang = get_user_lang(user_id) or "en"
    
    # Текст-инструкция (например: "Напишите текст для проверки...")
    msg_text = TEXTS["grammar_menu"].get(lang, TEXTS["grammar_menu"]["en"])
    
    await callback.message.answer(msg_text)
    await state.set_state(GrammarStates.waiting_for_text)
    await callback.answer()

from langdetect import detect, DetectorFactory
from grammar import check_grammar_with_gemini

# Чтобы результаты были стабильными
DetectorFactory.seed = 0

@dp.message(GrammarStates.waiting_for_text)
async def process_grammar(message: Message, state: FSMContext):
    user_id = message.from_user.id
    lang = get_user_lang(user_id) or "en"
    text = message.text

    # 1. Проверка длины
    if len(text) < 3:
        await message.answer(TEXTS["grammar_short"][lang])
        return

    # 2. Проверка языка через langdetect
    try:
        detected_lang = detect(text)
        if detected_lang != 'en':
            await message.answer(TEXTS["grammar_not_english"][lang])
            return
    except:
        # Если текст — это цифры или смайлики, langdetect выдаст ошибку
        await message.answer(TEXTS["grammar_not_english"][lang])
        return

    # 3. Отправка к Gemini
    wait_msg = await message.answer("🔍 ...")
    
    # Не забудь, что теперь функция должна принимать и текст, и lang!
    result = await check_grammar_with_gemini(text, lang)
    
    await wait_msg.delete()

    if result == "GRAMMAR_IS_PERFECT":
        await message.answer(TEXTS["grammar_perfect"][lang])
    elif result:
        await message.answer(result, parse_mode="Markdown")
    else:
        await message.answer("❌ AI Error. Try later.")
    
    await state.clear()
# ------------------------------ CHANNAL POSTS -------------------------------

@dp.callback_query(lambda c: c.data.startswith("quiz_ans:"))
async def handle_quiz_answer(callback: CallbackQuery):
    # Достаем флаг ответа (1 или 0)
    CHANNEL_ID = "@the_english_map" # Тот же ID, что и для отправки
    
    try:
        # Проверяем статус пользователя в канале
        user_status = await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=callback.from_user.id)
        
        # Если статус 'left' (вышел) или 'kicked' (забанен) — значит не подписан
        if user_status.status == "left":
            await callback.answer(
                text="⚠️ Javobni ko'rish uchun kanalga obuna bo'ling!", 
                show_alert=True
            )
            return
            
    except Exception as e:
        # Если бот не может проверить (например, не админ), просто пропускаем проверку
        print(f"Ошибка проверки подписки: {e}")

    is_correct = callback.data.split(":")[1]
    
    if is_correct == "1":
        # show_alert=True делает всплывающее окно с кнопкой "ОК"
        await callback.answer(
            text="✅ To'gri javob!", 
            show_alert=True
        )
    else:
        await callback.answer(
            text="❌ Noto'g'ri. Boshqasini tanlab ko'rin!", 
            show_alert=False # Просто маленькая плашка сверху
        )
# ------------------------------ RUN BOT -------------------------------------

async def main():
    # --- 1. Инициализация ---
    # Блок с "Королем Английского" больше не нужен, удаляем или комментируем:
    # conn = get_connection() ... cur.execute(...) ... conn.close()

    print("🚀 Старт инициализации...")
    init_db() 

    # --- 2. Настройка планировщика ---
    # Очищаем старые задачи
    scheduler.remove_all_jobs()

    # СТАВИМ РЕАЛЬНЫЙ ГРАФИК: 1-е число месяца, 00:00
    scheduler.add_job(
        monthly_reset_job, 
        "cron", 
        day=1, 
        hour=0, 
        minute=0, 
        args=[bot],
        id="monthly_reset_final"
    )

    # Запускаем планировщик
    scheduler.start()
    
    # --- 3. Логирование задач ---
    jobs = scheduler.get_jobs()
    print(f"⏰ Задач в очереди: {len(jobs)}")
    for j in jobs:
        print(f"   ∟ {j.id} - след. запуск: {j.next_run_time}")

    # --- 4. Запуск бота ---
    await bot.delete_webhook(drop_pending_updates=True)
    print("✅ Бот онлайн!")

    # Запускаем только поллинг (основной процесс бота)
    await dp.start_polling(bot, skip_updates=True)

if __name__ == "__main__":
    from db import init_db
    init_db()

    cleanup_empty_lists()
    import logging
    # Включаем логирование, чтобы увидеть скрытые ошибки планировщика
    logging.basicConfig(level=logging.INFO) 
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("⭕ Бот остановлен!")