import datetime
import urllib.parse
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from db import get_connection
from storage import get_user_lang, add_points, get_daily_questions
from texts import TEXTS

router = Router()

class DailyQuizStates(StatesGroup):
    working = State()

def can_user_play(user_id):
    conn = get_connection()
    cur = conn.cursor()
    today = datetime.date.today().isoformat()
    cur.execute("SELECT last_quiz_date FROM users WHERE user_id = ?", (user_id,))
    row = cur.fetchone()
    conn.close()
    return not (row and row[0] == today)

def set_quiz_done(user_id):
    conn = get_connection()
    cur = conn.cursor()
    today = datetime.date.today().isoformat()
    cur.execute("UPDATE users SET last_quiz_date = ? WHERE user_id = ?", (today, user_id))
    conn.commit()
    conn.close()

async def send_quiz_step(message: Message, state: FSMContext, lang: str):
    data = await state.get_data()
    idx = data['idx']
    questions = data['questions']
    
    q_id, q_text, opt_a, opt_b, opt_c, _ = questions[idx]
    
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=opt_a, callback_data=f"dq_A")],
        [InlineKeyboardButton(text=opt_b, callback_data=f"dq_B")],
        [InlineKeyboardButton(text=opt_c, callback_data=f"dq_C")]
    ])
    
    # "Вопрос №1 из 2..."
    text = TEXTS["quiz_step"][lang].format(step=idx+1, question=q_text)
    await message.answer(text, reply_markup=kb, parse_mode="HTML")

@router.message(Command("quiz"))
async def start_quiz(message: Message, state: FSMContext):
    await state.clear()
    user_id = message.from_user.id
    lang = get_user_lang(user_id) or "en"
    
    if not can_user_play(user_id):
        await message.answer(TEXTS["quiz_limit"][lang])
        
        bot_info = await message.bot.get_me()
        ref_link = f"https://t.me/{bot_info.username}?start={user_id}"
        share_msg = urllib.parse.quote(TEXTS["share_message"][lang])
        share_url = f"https://t.me/share/url?url={ref_link}&text={share_msg}"
        
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text=TEXTS["share_button"][lang], url=share_url))
        await message.answer(TEXTS["quiz_invite_friend"][lang], reply_markup=kb.as_markup(), parse_mode="HTML")
        return

    questions = get_daily_questions() # Должна возвращать LIMIT 2 (изменили в storage)
    if len(questions) < 2:
        await message.answer(TEXTS["quiz_preparing"][lang])

        bot_info = await message.bot.get_me()
        ref_link = f"https://t.me/{bot_info.username}?start={user_id}"
        share_msg = urllib.parse.quote(TEXTS["share_message"][lang])
        share_url = f"https://t.me/share/url?url={ref_link}&text={share_msg}"
        
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text=TEXTS["share_button"][lang], url=share_url))
        await message.answer(TEXTS["quiz_invite_friend"][lang], reply_markup=kb.as_markup(), parse_mode="HTML")
        return

    await state.update_data(questions=questions, idx=0, score=0)
    await state.set_state(DailyQuizStates.working)
    await send_quiz_step(message, state, lang)

@router.callback_query(DailyQuizStates.working, F.data.startswith("dq_"))
async def handle_dq_answer(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    lang = get_user_lang(user_id) or "en"
    data = await state.get_data()
    
    idx = data['idx']
    questions = data['questions']
    score = data['score']
    
    user_choice = callback.data.split("_")[1]
    correct_choice = questions[idx][5] # Индекс correct_option в кортеже БД
    
    if user_choice == correct_choice:
        score += 10
        await callback.answer(TEXTS["quiz_correct"][lang])
    else:
        await callback.answer(TEXTS["quiz_wrong"][lang].format(correct=correct_choice), show_alert=True)
    
    if idx + 1 < len(questions):
        await state.update_data(idx=idx + 1, score=score)
        await callback.message.delete()
        await send_quiz_step(callback.message, state, lang)
    else:
        # Финиш
        add_points(user_id, score)
        set_quiz_done(user_id)
        
        p_text = TEXTS["profile_point"][lang]
        final_text = TEXTS["quiz_final_score"][lang].format(points=score, p_text=p_text)
        
        await callback.message.edit_text(final_text, parse_mode="HTML")
        await state.clear()