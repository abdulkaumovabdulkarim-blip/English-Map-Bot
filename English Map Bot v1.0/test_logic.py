import random
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram import types
from aiogram.types import CallbackQuery

from storage import get_user_lang, set_user_level
from texts import TEXTS

from questions import (
    A1_QUESTIONS,
    A2_QUESTIONS,
    B1_QUESTIONS,
    B2_QUESTIONS,
    C1_QUESTIONS,
    C2_QUESTIONS,
)

# =====================
# FSM States
# =====================

class TestStates(StatesGroup):
    waiting_for_answer = State()


# =====================
# Generate Test
# =====================

def generate_test():
    test = []
    test.extend(random.sample(A1_QUESTIONS, 4))
    test.extend(random.sample(A2_QUESTIONS, 4))
    test.extend(random.sample(B1_QUESTIONS, 4))
    test.extend(random.sample(B2_QUESTIONS, 3))
    test.extend(random.sample(C1_QUESTIONS, 3))
    test.extend(random.sample(C2_QUESTIONS, 2))
    return test


# =====================
# Start Test
# =====================

async def start_test(callback: CallbackQuery, state: FSMContext):
    test = generate_test()

    await state.update_data(test=test, index=0, score=0)

    user_id = int(callback.from_user.id)
    lang = get_user_lang(user_id)

    await callback.bot.send_message(
        user_id,
        TEXTS["test_start"][lang]
    )

    await ask_next_question(callback, state)


# =====================
# Ask Question
# =====================

async def ask_next_question(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    test = data["test"]
    index = data["index"]

    if index >= len(test):
        return  # finished

    q = test[index]

    keyboard = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [types.InlineKeyboardButton(text=opt, callback_data=f"ans_{i}")]
            for i, opt in enumerate(q["options"])
        ]
    )

    await callback.bot.send_message(
        callback.from_user.id,
        f"{index+1}) {q['question']}",
        reply_markup=keyboard
    )

    await state.set_state(TestStates.waiting_for_answer)


# =====================
# Process Answer
# =====================

async def process_answer(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    test = data["test"]
    index = data["index"]

    correct = test[index]["correct"]
    user_choice = int(callback.data.split("_")[1])

    # score update
    if user_choice == correct:
        data["score"] += 1

    data["index"] += 1
    await state.update_data(**data)

    # remove previous question
    try:
        await callback.message.delete()
    except:
        pass

    # finish test?
    if data["index"] >= len(test):
        score = data["score"]
        new_level_str = calculate_level(score) 
        user_id = int(callback.from_user.id)
        
        # 1. Получаем язык пользователя
        from storage import get_user_lang, get_profile_data, add_points, set_user_level
        lang = get_user_lang(user_id)

        # 2. Получаем старые данные для сравнения
        # get_profile_data возвращает (points, level, lang)
        _, old_level_str, _ = get_profile_data(user_id)

        # 3. Обновляем уровень в базе (тот, что получили по результатам теста)
        set_user_level(user_id, new_level_str)

        # 4. Проверяем, вырос ли уровень, и начисляем очки
        bonus_awarded = False
        levels_order = ["0", "A1", "A2", "B1", "B2", "C1", "C2"]
        
        # Защита: если в базе было N/A или None, ставим "0"
        old_lvl = old_level_str if old_level_str in levels_order else "0"
        
        if levels_order.index(new_level_str) > levels_order.index(old_lvl):
            add_points(user_id, 125) # 25 за прохождение + 100 бонус
            bonus_awarded = True
        else:
            add_points(user_id, 25) # Только 25 за прохождение

        # 5. Сборка текста сообщения
        # Убедись, что в TEXTS["test_finished"] есть ключи {score} и {level}
        text = TEXTS["test_finished"][lang].format(score=score, level=new_level_str)
        
        if bonus_awarded:
            # Добавляем текст поздравления из texts.py
            text += TEXTS["level_up_bonus"].get(lang, TEXTS["level_up_bonus"]["en"])

        # 6. Отправка и очистка состояния
        await callback.bot.send_message(user_id, text, parse_mode="Markdown")
        await state.clear()
        return

    # ask next question
    await ask_next_question(callback, state)


# =====================
# Level Calculation
# =====================

def calculate_level(score: int):
    if score <= 3:
        return "A1"
    elif score <= 7:
        return "A2"
    elif score <= 12:
        return "B1"
    elif score <= 13:
        return "B2"
    elif score <= 17:
        return "C1"
    else:
        return "C2"


