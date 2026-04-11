from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from typing import Callable, Dict, Any, Awaitable
# Импортируй свою функцию получения языка (укажи правильный путь к файлу)
from storage import get_user_lang 

class SubscriptionMiddleware(BaseMiddleware):
    def __init__(self, bot, channel_id, channel_url):
        self.bot = bot
        self.channel_id = channel_id
        self.channel_url = channel_url
        super().__init__()

    async def __call__(
        self,
        handler: Callable[[Any, Dict[str, Any]], Awaitable[Any]],
        event: Message | CallbackQuery, # Теперь VS Code "подсветит" код
        data: Dict[str, Any]
    ) -> Any:
        user_id = event.from_user.id
        
        # 1. Разрешаем старт и смену языка без проверки
        if isinstance(event, Message) and event.text:
            if event.text.startswith(("/start", "/language")):
                return await handler(event, data)

        # 2. Разрешаем кнопку проверки
        if isinstance(event, CallbackQuery) and event.data == "check_sub":
            return await handler(event, data)

        # 3. Проверка подписки
        try:
            member = await self.bot.get_chat_member(chat_id=self.channel_id, user_id=user_id)
            
            if member.status in ["member", "administrator", "creator"]:
                return await handler(event, data)
            else:
                # Если статус "left" или "kicked" — идем к блокировке (пункт 4)
                pass 

        except Exception as e:
            # Если это сетевая ошибка или ошибка API — лучше пропустить юзера, 
            # чтобы бот не «умирал» для всех при сбоях Telegram
            print(f"⚠️ Ошибка API при проверке подписки: {e}")
            return await handler(event, data)

        # 4. Если не подписан — определяем язык и блокируем
        lang = get_user_lang(user_id) or "en" # Получаем из базы, если нет — ставим "en"

        texts = {
            "ru": "🔒 **Доступ ограничен.**\n\nПожалуйста, подпишитесь на наш канал, чтобы использовать все функции бота!",
            "uz": "🔒 **Kirish cheklangan.**\n\nBotning barcha funksiyalaridan foydalanish uchun kanalimizga a'zo bo'ling!",
            "en": "🔒 **Access restricted.**\n\nPlease subscribe to our channel to use all the bot's features!"
        }

        btn_sub = {
            "ru": "📢 Подписаться на канал",
            "uz": "📢 Kanalga a'zo bo'lish",
            "en": "📢 Subscribe to the channel"
        }

        btn_check = {
            "ru": "✅ Я подписался",
            "uz": "✅ A'zo bo'ldim",
            "en": "✅ I subscribed"
        }

        alert_text = {
            "ru": "Сначала подпишитесь на канал!",
            "uz": "Avval kanalga a'zo bo'ling!",
            "en": "Please subscribe to the channel first!"
        }

        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text=btn_sub.get(lang, btn_sub["en"]), url=self.channel_url)],
            [InlineKeyboardButton(text=btn_check.get(lang, btn_check["en"]), callback_data="check_sub")]
        ])
        
        message_text = texts.get(lang, texts["en"])
        
        if isinstance(event, Message):
            await event.answer(message_text, reply_markup=keyboard)
        elif isinstance(event, CallbackQuery):
            await event.answer(alert_text.get(lang, alert_text["en"]), show_alert=True)
            # Чтобы не спамить сообщениями, проверяем, не отправлено ли уже такое
            try:
                await event.message.edit_text(message_text, reply_markup=keyboard)
            except Exception:
                await event.message.answer(message_text, reply_markup=keyboard)
        
        return