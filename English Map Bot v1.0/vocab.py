# vocab.py

import random
import re
from aiogram import F
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram import Router
from aiogram import F
from aiogram.types import CallbackQuery, Message, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.fsm.context import FSMContext

router = Router()


from storage import (
    add_vocab_word,
    get_vocab_lists,
    get_vocab_words,
    delete_vocab_word,
    delete_vocab_word_by_id,
    set_word_learned_status,
    delete_entire_list
)

from storage import get_user_lang
from texts import TEXTS
from math import ceil
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# ==================================================
# FSM STATES
# ==================================================

class VocabStates(StatesGroup):
    menu = State()
    waiting_list_name = State()
    viewing_list = State()
    adding_words = State()
    choosing_mode = State()
    deleting_word = State() 
    learning = State()
    choosing_filter = State() # Выбор: все слова или только невыученные

# ==================================================
# DELETE
# ==================================================

async def safe_delete(message):
    try:
        await message.delete()
    except:
        pass

# ==================================================
# HELPERS
# ==================================================
def is_valid_entry(entry: str) -> bool:
    entry = entry.strip()

    if '-' not in entry or not entry.endswith(';'):
        return False

    parts = entry.split('-', 1)
    if len(parts) != 2:
        return False

    word = parts[0].strip()
    meaning = parts[1].strip(';').strip()

    return bool(word) and bool(meaning)


def parse_and_validate_vocab(text: str):
    """
    Returns:
    - list of dicts [{"word": ..., "meaning": ...}] if ALL valid
    - None if ANY invalid
    """
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    if not lines:
        return None

    for line in lines:
        if not is_valid_entry(line):
            return None

    result = []
    for line in lines:
        word, meaning = line.split('-', 1)
        result.append({
            "word": word.strip(),
            "meaning": meaning.strip().rstrip(';').strip()
        })

    return result





def menu_keyboard(lang):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=TEXTS["buttons"]["create_list"][lang], callback_data="vocab_create")],
        [InlineKeyboardButton(text=TEXTS["buttons"]["see_lists"][lang], callback_data="vocab_lists")]
    ])


def add_word_keyboard(lang):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=TEXTS["buttons"]["add_word"][lang], callback_data="vocab_add_word")],
        [InlineKeyboardButton(text=TEXTS["buttons"]["start_learning"][lang], callback_data="vocab_start_learning")]
    ])


def mode_keyboard(lang):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=TEXTS["buttons"]["mode_wm"][lang], callback_data="mode_wm")],
        [InlineKeyboardButton(text=TEXTS["buttons"]["mode_mw"][lang], callback_data="mode_mw")],
        [InlineKeyboardButton(text=TEXTS["buttons"]["mode_random"][lang], callback_data="mode_random")]
    ])

def filter_keyboard(lang):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=TEXTS["buttons"]["unlearned_only"][lang], callback_data="filter_unlearned")],
        [InlineKeyboardButton(text=TEXTS["buttons"]["all_words"][lang], callback_data="filter_all")]
    ])

def learning_keyboard(lang, is_learned=0):
    buttons = []
    
    # Ряд с кнопками действий
    action_row = []
    
    # Добавляем кнопку "Выучено" ТОЛЬКО если статус is_learned == 0
    if not is_learned:
        action_row.append(
            InlineKeyboardButton(text=TEXTS["buttons"]["learned"][lang], callback_data="vocab_learned")
        )
    else:
        action_row.append(
            InlineKeyboardButton(
                text=TEXTS["buttons"]["unlearned"][lang], 
                callback_data="vocab_unlearned" # Новый callback
            )
        )
    
    # Кнопка "Далее" есть всегда
    action_row.append(
        InlineKeyboardButton(text=TEXTS["buttons"]["next"][lang], callback_data="vocab_next")
    )
    
    buttons.append(action_row)
    
    # Ряд с кнопкой "Стоп"
    buttons.append([
        InlineKeyboardButton(text=TEXTS["buttons"]["stop"][lang], callback_data="vocab_stop")
    ])
    
    return InlineKeyboardMarkup(inline_keyboard=buttons)

# ==================================================
# /vocab ENTRY
# ==================================================

async def vocab_start(message: Message, state: FSMContext):
    user_id = message.from_user.id
    lang = get_user_lang(user_id)

    await state.clear()
    await state.set_state(VocabStates.menu)

    await message.answer(
        TEXTS["vocab"]["menu"][lang],
        reply_markup=menu_keyboard(lang)
    )


# ==================================================
# CREATE LIST
# ==================================================

async def create_list(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    lang = get_user_lang(callback.from_user.id)

    await safe_delete(callback.message)

    await state.set_state(VocabStates.waiting_list_name)
    await callback.message.answer(TEXTS["vocab"]["create_list"][lang])


async def receive_list_name(message: Message, state: FSMContext):
    user_id = message.from_user.id
    lang = get_user_lang(user_id)

    list_name = message.text.strip()
    if not list_name:
        return

    await state.update_data(current_list=list_name)
    await state.set_state(VocabStates.viewing_list)

    await message.answer(
        TEXTS["vocab"]["list_created"][lang].format(list_name=list_name),
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text=TEXTS["buttons"]["add_word"][lang], callback_data="vocab_add_word")]
        ])
    )


# ==================================================
# SEE ALL LISTS
# ==================================================

async def show_lists(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    user_id = callback.from_user.id
    lang = get_user_lang(user_id)

    await safe_delete(callback.message)

    lists = get_vocab_lists(user_id)
    if not lists:
        await callback.message.answer(TEXTS["vocab"]["no_lists"][lang])
        return

    keyboard = []
    for name in lists:
        if name and str(name).strip(): 
            keyboard.append([
                InlineKeyboardButton(text=str(name), callback_data=f"open_{name}")
            ])
        else:
            print("⚠️ Обнаружен пустой список в базе, пропускаю его.")

    keyboard.append([InlineKeyboardButton(text=TEXTS["buttons"]["create_list"][lang], callback_data="vocab_create")])

    await state.set_state(VocabStates.menu)
    await callback.message.answer(
        TEXTS["vocab"]["all_lists"][lang],
        reply_markup=InlineKeyboardMarkup(inline_keyboard=keyboard)
    )


# ==================================================
# OPEN ONE LIST
# ==================================================

WORDS_PER_PAGE = 10  # Сколько слов показывать на одной странице

def list_actions_keyboard(lang, list_name, page, total_pages):
    buttons = []
    
    # 1. Навигация
    nav_row = []
    if page > 1:
        nav_row.append(InlineKeyboardButton(text=TEXTS["buttons"]["prev_page"][lang], callback_data=f"page_{list_name}_{page-1}"))
    if page < total_pages:
        nav_row.append(InlineKeyboardButton(text=TEXTS["buttons"]["next_page"][lang], callback_data=f"page_{list_name}_{page+1}"))
    if nav_row: buttons.append(nav_row)

    # 2. Обучение и Добавление
    buttons.append([InlineKeyboardButton(text=TEXTS["buttons"]["start_learning"][lang], callback_data="vocab_start_learning")])
    buttons.append([
        InlineKeyboardButton(text=TEXTS["buttons"]["add_word"][lang], callback_data="vocab_add_word"),
        InlineKeyboardButton(text=TEXTS["buttons"]["delete_word"][lang], callback_data="vocab_delete")
    ])

    # 3. Удаление ВСЕГО списка (новая кнопка)
    buttons.append([
        InlineKeyboardButton(text=TEXTS["buttons"]["delete_list"][lang], callback_data=f"confirm_del_list_{list_name}")
    ])

    bot_username = "Englishmapbot" # Без собаки @ для ссылки

    # Заменяем пробелы на подчеркивания для ссылки
    encoded_name = list_name.replace(" ", "_")
    
    # Ссылка, которая сразу открывает список контактов для пересылки
    base_url = f"https://t.me/{bot_username}?start=share_{encoded_name}"
    share_url = f"https://t.me/share/url?url={base_url}&text=Check out my vocabulary list: {list_name}!"
    
    # Исправляем ключ: берем из TEXTS["buttons"]["share_list"]
    buttons.append([
        InlineKeyboardButton(text="🔗 " + TEXTS["buttons"]["share_list"][lang], url=share_url)
    ])

    # 4. Назад
    buttons.append([InlineKeyboardButton(text=TEXTS["buttons"]["back"][lang], callback_data="vocab_lists")])
    
    return InlineKeyboardMarkup(inline_keyboard=buttons)

@router.callback_query(F.data.startswith("open_") | F.data.startswith("page_"))
async def open_list(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    user_id = callback.from_user.id
    lang = get_user_lang(user_id) or "en"

    # Логика определения страницы
    if callback.data.startswith("open_"):
        list_name = callback.data.replace("open_", "")
        page = 1
    else:
        parts = callback.data.split("_")
        list_name = parts[1]
        page = int(parts[2])

    words = get_vocab_words(user_id, list_name)
    await state.update_data(current_list=list_name)
    
    total_pages = ceil(len(words) / WORDS_PER_PAGE) if words else 1
    
    text = f"📂 {TEXTS['vocab']['list_title'][lang]} <b>{list_name}</b>\n"
    if total_pages > 1:
        text += f"📄 {TEXTS['vocab']['page'][lang]}: {page}/{total_pages}\n"
    text += "━━━━━━━━━━━━━━\n\n"

    if not words:
        text += TEXTS["vocab"]["empty_list"][lang]
    else:
        start = (page - 1) * WORDS_PER_PAGE
        current_words = words[start : start + WORDS_PER_PAGE]

        for row in current_words:
            # БЕЗОПАСНОЕ извлечение: word - индекс 1, meaning - индекс 2
            word, meaning = row[1], row[2]
            is_learned = row[3] if len(row) > 3 else False 
            icon = "✅" if is_learned else "❌"
            text += f"{icon} <b>{word}</b> - {meaning}\n"

    await callback.message.edit_text(
        text, 
        parse_mode="HTML",
        reply_markup=list_actions_keyboard(lang, list_name, page, total_pages)
    )

# ==================================================
# DELETE ONE LIST
# ==================================================

@router.callback_query(F.data.startswith("confirm_del_list_"))
async def ask_delete_list(callback: CallbackQuery):
    list_name = callback.data.replace("confirm_del_list_", "")
    lang = get_user_lang(callback.from_user.id)
    
    text = TEXTS["vocab"]["confirm_delete"][lang].format(list_name)
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=TEXTS["buttons"]["confirm_yes"][lang], callback_data=f"final_del_list_{list_name}"),
            InlineKeyboardButton(text=TEXTS["buttons"]["confirm_no"][lang], callback_data=f"open_{list_name}")
        ]
    ])
    await callback.message.edit_text(text, parse_mode="HTML", reply_markup=keyboard)

@router.callback_query(F.data.startswith("final_del_list_"))
async def execute_delete_list(callback: CallbackQuery, state: FSMContext):
    list_name = callback.data.replace("final_del_list_", "")
    user_id = callback.from_user.id
    lang = get_user_lang(user_id)

    # Вызываем твою функцию удаления из БД
    delete_entire_list(user_id, list_name)

    await callback.answer(TEXTS["vocab"]["list_deleted"][lang], show_alert=True)
    
    # Возвращаемся в главное меню словаря (замени на свою функцию вызова списков)
    await vocab_lists_handler(callback, state)

@router.callback_query(F.data == "see_lists")
async def vocab_lists_handler(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    lang = get_user_lang(user_id) or "en"
    
    lists = get_vocab_lists(user_id) 
    
    if not lists:
        await callback.message.edit_text(
            TEXTS["vocab"]["no_lists"][lang],
            reply_markup=menu_keyboard(lang) 
        )
        return

    # 1. Собираем кнопки прямо здесь из твоего списка 'lists'
    keyboard = []
    for name in lists:
        keyboard.append([
            InlineKeyboardButton(text=f"📂 {name}", callback_data=f"open_{name}")
        ])

    # 2. Добавляем кнопку "Создать список" вниз
    keyboard.append([
        InlineKeyboardButton(
            text=TEXTS["buttons"]["create_list"][lang],
            callback_data="vocab_create"
        )
    ])

    # 3. Упаковываем это в объект клавиатуры
    markup = InlineKeyboardMarkup(inline_keyboard=keyboard)

    # 4. Редактируем сообщение, передавая готовую клавиатуру 'markup'
    await callback.message.edit_text(
        TEXTS["vocab"]["all_lists"][lang],
        reply_markup=markup
    )
# ==================================================
# ADD WORDS
# ==================================================

async def add_word(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    lang = get_user_lang(callback.from_user.id)

    await safe_delete(callback.message)

    await state.set_state(VocabStates.adding_words)
    await callback.message.answer(TEXTS["vocab"]["send_words"][lang],parse_mode="HTML")

def parse_vocab_text(text: str):
    pairs = []
    errors = []

    # 1. Разбиваем по символу ";", который ОБЯЗАТЕЛЕН в конце каждой пары
    entries = text.split(";")

    for i, entry in enumerate(entries, start=1):
        # Очищаем от пробелов И переносов строк по краям
        entry = entry.strip()
        
        if not entry:
            continue

        # ЗАПЛАТКА: заменяем все виды тире на обычный дефис
        entry = entry.replace("—", "-").replace("–", "-")

        # Проверяем наличие дефиса
        if "-" not in entry:
            errors.append(i)
            continue
            
        # rsplit("-", 1) — берем только ПОСЛЕДНИЙ дефис как разделитель
        parts = entry.rsplit("-", 1)
        
        word = parts[0].strip()
        meaning = parts[1].strip()

        # Дополнительная очистка: убираем случайные переносы строк внутри слов
        word = word.replace("\n", " ").replace("\r", "")
        meaning = meaning.replace("\n", " ").replace("\r", "")

        if not word or not meaning:
            errors.append(i)
            continue

        pairs.append({
            "word": word,
            "meaning": meaning
        })

    return pairs, errors

# ==================================================
# RECEIVE WORDS (CRITICAL)
# ==================================================

async def receive_words(message: Message, state: FSMContext):
    user_id = message.from_user.id
    lang = get_user_lang(user_id)

    data = await state.get_data()
    list_name = data.get("current_list")

    parsed = parse_and_validate_vocab(message.text)

    if parsed is None:
        await message.answer(TEXTS["vocab"]["wrong_input"][lang], parse_mode="HTML")
        return

    for item in parsed:
        add_vocab_word(
        user_id,
        list_name,
        item["word"],
        item["meaning"]
        )

    await state.set_state(VocabStates.viewing_list)
    
    await message.answer(
        TEXTS["vocab"]["word_added"][lang],
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text=TEXTS["buttons"]["see_words"][lang], callback_data=f"open_{list_name}")],
            [InlineKeyboardButton(text=TEXTS["buttons"]["add_word"][lang], callback_data="vocab_add_word")]
        ])
    )



# ==================================================
# START LEARNING
# ==================================================

async def choose_filter(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    lang = get_user_lang(callback.from_user.id)
    await state.set_state(VocabStates.choosing_filter)
    await callback.message.edit_text(TEXTS["vocab"]["choose_filter"][lang], reply_markup=filter_keyboard(lang))

@router.callback_query(F.data.startswith("filter_"))
async def set_filter(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    user_id = callback.from_user.id
    lang = get_user_lang(user_id)
    
    data = await state.get_data()
    list_name = data.get("current_list")
    filter_type = callback.data.split("_")[1] # 'all' или 'unlearned'

    words = get_vocab_words(user_id, list_name) # Предположим, теперь возвращает (id, word, meaning, is_learned)
    
    if filter_type == "unlearned":
        words = [w for w in words if w[3] == 0] # Фильтруем только невыученные (индекс 3 - это is_learned)

    if not words:
        await callback.message.answer(TEXTS["vocab"]["no_unlearned_words"][lang] if filter_type == "unlearned" else TEXTS["vocab"]["empty_list"][lang])
        return

    await state.update_data(words=words)
    await state.set_state(VocabStates.choosing_mode)
    await callback.message.edit_text(TEXTS["vocab"]["choose_mode"][lang], reply_markup=mode_keyboard(lang))


async def set_mode(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    mode = callback.data.replace("mode_", "")
    await state.update_data(mode=mode)

    # УДАЛЯЕМ старое меню выбора режима, чтобы оно не мешалось
    await safe_delete(callback.message)

    await send_question(callback, state)


# ==================================================
# LEARNING CORE
# ==================================================

async def send_question(event, state: FSMContext):
    user_id = event.from_user.id 
    lang = get_user_lang(user_id) or "en"
    message = event.message if isinstance(event, CallbackQuery) else event

    data = await state.get_data()
    words = data.get("words", [])
    mode = data.get("mode")
    # Достаем список ID, которые уже показывали
    shown_ids = data.get("shown_ids", [])

    if not words:
        await message.answer(TEXTS["vocab"]["empty_list"][lang])
        return

    # --- ЛОГИКА ИСКЛЮЧЕНИЯ ПОВТОРОВ ---
    # Оставляем только те слова, ID которых НЕТ в списке показанных
    remaining_words = [w for w in words if w[0] not in shown_ids]

    # Если все слова из списка уже были показаны — начинаем заново
    if not remaining_words:
        shown_ids = []
        remaining_words = words
        # (Опционально) можно отправить сообщение "Цикл завершен, идем по второму кругу!"

    # Выбираем случайное слово из оставшихся
    pair = random.choice(remaining_words)
    word_id, word, meaning, is_learned = pair

    # Добавляем ID текущего слова в список показанных
    shown_ids.append(word_id)
    # Сохраняем обновленный список показанных ID обратно в state
    await state.update_data(current_pair=pair, shown_ids=shown_ids)
    # ----------------------------------

    if mode == "random":
        current_mode = random.choice(["wm", "mw"])
    else:
        current_mode = mode

    await state.set_state(VocabStates.learning)

    tap_text = TEXTS["vocab"]["tap_to_reveal"][lang]

    if current_mode == "wm":
        text = f"📘 <b>{word}</b>\n\n{tap_text}\n<tg-spoiler>{meaning}</tg-spoiler>"
    else:
        text = f"🧠 <b>{meaning}</b>\n\n{tap_text}\n<tg-spoiler>{word}</tg-spoiler>"

    await message.answer(
        text,
        parse_mode="HTML",
        reply_markup=learning_keyboard(lang, is_learned=is_learned)
    )


async def next_word(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await safe_delete(callback.message)

    await send_question(callback, state)


async def stop_learning(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    lang = get_user_lang(callback.from_user.id)

    await safe_delete(callback.message)

    await state.set_state(VocabStates.menu)
    await callback.message.answer(TEXTS["vocab"]["stopped"][lang], reply_markup=menu_keyboard(lang))


def after_add_keyboard(lang: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text=TEXTS["vocab"]["add_word"][lang],
                callback_data="vocab_add"
            )
        ],
        [
            InlineKeyboardButton(
                text=TEXTS["vocab"]["start_learning"][lang],
                callback_data="vocab_start_learning"
            )
        ]
    ])
# ==================================================
# DELETING PROCESS
# ==================================================

@router.callback_query(F.data == "vocab_delete")
async def start_delete(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    user_id = callback.from_user.id
    lang = get_user_lang(user_id)

    data = await state.get_data()
    list_name = data.get("current_list")

    words = get_vocab_words(user_id, list_name)

    if not words:
        await callback.message.answer(TEXTS["vocab"]["empty_list"][lang])
        return

    text = TEXTS['vocab']['choose_word_to_delete_title'][lang]

    for i, row in enumerate(words, start=1):
        word = row[1]    # Берем второй элемент
        meaning = row[2] # Берем третий элемент
        text += f"{i}. <b>{word}</b> — {meaning}\n"

    text += f"\n{TEXTS['vocab']['send_number'][lang]}"

    await state.update_data(words=words)
    await state.set_state(VocabStates.deleting_word)

    await callback.message.answer(
        text,
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(
                    text=TEXTS["buttons"]["cancel"][lang],
                    callback_data="vocab_cancel"
                )]
            ]
        )
    )

@router.message(VocabStates.deleting_word)
async def receive_delete_number(message: Message, state: FSMContext):
    user_id = message.from_user.id
    lang = get_user_lang(user_id)

    if not message.text.isdigit():
        await wrong_delete_input(message, lang)
        return

    index = int(message.text)
    data = await state.get_data()
    words = data.get("words", [])
    list_name = data.get("current_list")

    if index < 1 or index > len(words):
        await wrong_delete_input(message, lang)
        return

    # Берем нужную строку из списка
    selected_row = words[index - 1]
    
    # Извлекаем ID (он всегда первый - индекс 0)
    word_id = selected_row[0]
    
    # Теперь удаляем спокойно
    delete_vocab_word_by_id(word_id)

    # После удаления получаем обновленный список слов, чтобы правильно показать страницу
    updated_words = get_vocab_words(user_id, list_name)
    total_words = len(updated_words)
    total_pages = ceil(total_words / WORDS_PER_PAGE) if total_words > 0 else 1
    
    # Возвращаемся в режим просмотра списка
    await state.set_state(VocabStates.viewing_list)

    # ОТПРАВЛЯЕМ СООБЩЕНИЕ С ПРАВИЛЬНЫМИ АРГУМЕНТАМИ
    await message.answer(
        TEXTS["vocab"]["word_deleted"][lang],
        reply_markup=list_actions_keyboard(
            lang=lang, 
            list_name=list_name, 
            page=1, 
            total_pages=total_pages
        )
    )

async def wrong_delete_input(message: Message, lang: str):
    await message.answer(
        TEXTS["vocab"]["wrong_choice"][lang],
        reply_markup=InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text=TEXTS["buttons"]["delete_word"][lang],
                        callback_data="vocab_delete"
                    )
                ]
            ]
        )
    )

async def show_lists_after_cancel(callback: CallbackQuery, state: FSMContext):
    user = callback.from_user
    if not user:
        return

    user_id = user.id
    lang = get_user_lang(user_id)

    lists = get_vocab_lists(user_id)
    if not lists:
        await callback.message.answer(
            TEXTS["vocab"]["no_lists"][lang]
        )
        return

    keyboard = [
        [InlineKeyboardButton(text=name, callback_data=f"open_{name}")]
        for name in lists
    ]
    keyboard.append(
        [InlineKeyboardButton(
            text=TEXTS["buttons"]["create_list"][lang],
            callback_data="vocab_create"
        )]
    )

    await state.set_state(VocabStates.menu)

    await callback.message.answer(
        TEXTS["vocab"]["all_lists"][lang],
        reply_markup=InlineKeyboardMarkup(inline_keyboard=keyboard)
    )
@router.callback_query(F.data == "vocab_cancel")
async def cancel_vocab_action(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    # clear FSM state
    await state.clear()

    # show lists again
    await show_lists_after_cancel(callback, state)




@router.callback_query(F.data == "vocab_create")
async def _(callback: CallbackQuery, state: FSMContext):
    await create_list(callback, state)


@router.callback_query(F.data == "vocab_lists")
async def _(callback: CallbackQuery, state: FSMContext):
    await show_lists(callback, state)


@router.callback_query(F.data == "vocab_add")
async def _(callback: CallbackQuery, state: FSMContext):
    await add_word(callback, state)


@router.callback_query(F.data == "vocab_start_learning")
async def _(callback: CallbackQuery, state: FSMContext):
    await choose_filter(callback, state)


@router.callback_query(F.data.startswith("mode_"))
async def _(callback: CallbackQuery, state: FSMContext):
    await set_mode(callback, state)


@router.callback_query(F.data == "vocab_next")
async def _(callback: CallbackQuery, state: FSMContext):
    await next_word(callback, state)


@router.callback_query(F.data == "vocab_stop")
async def _(callback: CallbackQuery, state: FSMContext):
    await stop_learning(callback, state)

@router.message(VocabStates.adding_words)
async def _(message: Message, state: FSMContext):
    await receive_words(message, state)

@router.callback_query(F.data == "vocab_learned")
async def mark_as_learned(callback: CallbackQuery, state: FSMContext):
    await callback.answer("✅")
    data = await state.get_data()
    current_pair = data.get("current_pair") # (id, word, meaning, is_learned)
    
    if current_pair:
        set_word_learned_status(current_pair[0], 1) # Помечаем в БД как выученное

    # После нажатия "Выучено" сразу даем следующее слово
    await safe_delete(callback.message)
    await send_question(callback, state)

@router.callback_query(F.data == "vocab_unlearned")
async def mark_as_unlearned(callback: CallbackQuery, state: FSMContext):
    # 1. Подтверждаем получение колбэка (чтобы часики на кнопке пропали)
    await callback.answer("🔄")
    
    data = await state.get_data()
    current_pair = data.get("current_pair")

    if current_pair:
        from storage import set_word_learned_status
        # Устанавливаем статус 0 (НЕ выучено) в базе данных
        # current_pair[0] — это id слова
        set_word_learned_status(current_pair[0], 0)

    # 2. Удаляем текущее сообщение
    await safe_delete(callback.message)
    
    # 3. Отправляем следующее случайное слово
    await send_question(callback, state)

@router.callback_query(F.data.startswith("filter_"))
async def _(callback: CallbackQuery, state: FSMContext):
    await set_filter(callback, state)