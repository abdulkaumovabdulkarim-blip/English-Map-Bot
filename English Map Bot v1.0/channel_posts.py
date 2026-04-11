# channal_posts.py

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_channel_quiz_kb(options, correct_index):
    buttons = []
    for i, option in enumerate(options):
        # В callback_data зашиваем "quiz_ans:1" для правильного и "quiz_ans:0" для неверного
        is_correct = "1" if i == correct_index else "0"
        buttons.append([InlineKeyboardButton(
            text=option, 
            callback_data=f"quiz_ans:{is_correct}"
        )])
    
    return InlineKeyboardMarkup(inline_keyboard=buttons)