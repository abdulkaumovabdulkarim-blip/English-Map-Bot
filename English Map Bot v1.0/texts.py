# texts.py

TEXTS = {

    # ------------------------------
    # Welcome / Start messages
    # ------------------------------
    "start": {
        "en": (
        "Hello!\n\n"
        "I am your English Map bot — and your learning journey starts right here. 🌍\n\n"
        "Before we begin, let’s find out your current English level.\n"
        "If you need, change the language of the bot."
        ),
        "ru": (
        "Здравствуйте!\n\n"
        "Я бот English Map — и ваше путешествие в изучении английского начинается прямо здесь. 🌍\n\n"
        "Прежде чем мы начнём, давайте узнаем ваш текущий уровень английского.\n"
        "Если вам важно, измените язык бота."
        ),
        "uz": (
        "Salom!\n\n"
        "Men English Map botiman — va sizning ingliz tili bo‘yicha sayohatingiz aynan shu yerda boshlanadi. 🌍\n\n"
        "Boshlashdan oldin, keling, hozirgi ingliz tili darajangizni aniqlab olaylik."
        "Agar kerak bo'lsa, botning tilini o'zgartiring."
        ),
},

    # ------------------------------
    # Subscription check + language selection
    # ------------------------------
    "choose_language": {
        "en": "🎉 You are subscribed!\n\n🌍 Please choose your language:",
        "ru": "🎉 Вы подписаны!\n\n🌍 Пожалуйста, выберите язык:",
        "uz": "🎉 Siz obuna bo'lgansiz!\n\n🌍 Iltimos, tilni tanlang:"
    },

    "language_saved": {
        "en": "Great — language saved!",
        "ru": "Отлично — язык сохранён!",
        "uz": "Ajoyib — til saqlandi!"
    },

    "start_test_button": {
        "en": "Start test ▶️",
        "ru": "Начать тест ▶️",
        "uz": "Testni boshlash ▶️"
    },

    # ------------------------------
    # Test start message
    # ------------------------------
    "test_start": {
        "en": "🧪 Your English test is about to begin.\nYou’ll receive 20 questions one by one.\nDo your best — and good luck! 🍀",
        "ru": "🧪 Ваш тест по английскому начинается.\nВы получите 20 вопросов по одному.\nУдачи! 🍀",
        "uz": "🧪 Ingliz tili testi boshlanmoqda.\nSizga 20 ta savol navbatma-navbat beriladi.\nOmad! 🍀"
    },

    # ------------------------------
    # Test finished / results
    # ------------------------------
    "test_finished": {
        "en": "🎉 Test finished!\nYour score: {score} / 20\n📘 Your English level: *{level}*",
        "ru": "🎉 Тест завершён!\nВаш результат: {score} / 20\n📘 Ваш уровень английского: *{level}*",
        "uz": "🎉 Test tugadi!\nNatijangiz: {score} / 20\n📘 Ingliz tili darajangiz: *{level}*"
    },

    # ------------------------------
    # Profile section
    # ------------------------------
    "profile_title": {
        "en": "👤 Your Profile",
        "ru": "👤 Ваш профиль",
        "uz": "👤 Profilingiz"
    },

    "profile_level_not_tested": {
        "en": "Not tested yet ❔",
        "ru": "Тест ещё не проходили ❔",
        "uz": "Hali test topshirilmagan ❔"
    },

    "profile_text": {
        "en": (
            "👤 *Your Profile*\n"
            "━━━━━━━━━━━━━━\n"
            "🙋‍♂️ Name: {name}\n"
            "📘 Current English level: *{level}*\n\n"
            "✨ Keep learning and improving step by step!"
        ),
        "ru": (
            "👤 *Ваш профиль*\n"
            "━━━━━━━━━━━━━━\n"
            "🙋‍♂️ Имя: {name}\n"
            "📘 Текущий уровень английского: *{level}*\n\n"
            "✨ Продолжайте учиться и улучшать свои навыки!"
        ),
        "uz": (
            "👤 *Profilingiz*\n"
            "━━━━━━━━━━━━━━\n"
            "🙋‍♂️ Ism: {name}\n"
            "📘 Ingliz tili darajasi: *{level}*\n\n"
            "✨ O‘rganishda davom eting!"
        ),
    },
    # Добавь это в раздел profile section в texts.py
    "profile_points": {
        "en": "Points",
        "ru": "Очки",
        "uz": "Ballar"
    },
    "profile_ref_link": {
        "en": "Invite friends (+50 pts):",
        "ru": "Приглашай друзей (+50 очков):",
        "uz": "Do'stlarni taklif qiling (+50 ball):"
    },
    "new_ref_notification": {
        "en": "🎁 +50 points! Someone joined using your link!",
        "ru": "🎁 +50 очков! Кто-то зашел по вашей ссылке!",
        "uz": "🎁 +50 ball! Kimdir sizning havolangiz orqali kirdi!"
    },

    # ------------------------------
    # Help command
    # ------------------------------
    "profile_name": {
        "en": "Name",
        "ru": "Имя",
        "uz": "Ism"
    },

    "profile_level": {
        "en": "Current English level",
        "ru": "Текущий уровень английского",
        "uz": "Ingliz tili darajangiz"
    },

    "profile_footer": {
        "en": "✨ Keep learning and improving step by step!",
        "ru": "✨ Продолжайте учиться и улучшать свой уровень!",
        "uz": "✨ O‘rganishda davom eting va o‘sishda davom eting!"
    },
    "help": {
        "en": (
            "<b>🆘 Available commands</b>\n\n"
            "• /start — Restart the bot\n"
            "• /profile — View your stats and level\n"
            "• /grammar — AI Grammar Checker ✍️\n"  
            "• /quiz — Daily tasks\n"
            "• /vocab — Create and practice vocabulary lists\n"
            "• /test — Check your English level\n"
            "• /language — Change bot language\n"
            "• /about — Learn what this bot does\n"
            "• /help — Show this message\n\n"
            "<b>Need more help?</b> 😊\n"
            "Contact the developer: @Abdulkayumov"
        ),

        "ru": (
            "<b>🆘 Доступные команды</b>\n\n"
            "• /start — Перезапустить бота\n"
            "• /profile — Профиль и статистика\n"
            "• /grammar — ИИ-проверка грамматики ✍️\n" 
            "• /quiz — Ежедневные задания\n"
            "• /vocab — Личный словарь и практика слов\n"
            "• /test — Проверить уровень английского\n"
            "• /language — Сменить язык бота\n"
            "• /about — О возможностях бота\n"
            "• /help — Показать это сообщение\n\n"
            "<b>Нужна помощь?</b> 😊\n"
            "Свяжитесь с разработчиком: @Abdulkayumov"
        ),

        "uz": (
            "<b>🆘 Mavjud buyruqlar</b>\n\n"
            "• /start — Botni qayta ishga tushirish\n"
            "• /profile — Profil va statistikani ko‘rish\n"
            "• /grammar — AI Grammatika tekshiruvi ✍️\n" 
            "• /quiz — Kunlik vazifalar\n"
            "• /vocab — Lug‘atlar yaratish va mashq qilish\n"
            "• /test — Ingliz tili darajasini aniqlash\n"
            "• /language — Bot tilini o'zgartirish\n"
            "• /about — Bot imkoniyatlari haqida\n"
            "• /help — Ushbu yordam xabarini ko‘rsatish\n\n"
            "<b>Yana yordam kerakmi?</b> 😊\n"
            "Dasturchi bilan bog'laning: @Abdulkayumov"
        )
    },
    "choose_language": {
        "en": "🌍 Please choose your language:",
        "ru": "🌍 Пожалуйста, выберите язык:",
        "uz": "🌍 Iltimos, tilni tanlang:"
    },
    "language_updated": {
        "en": "✅ Language updated!",
        "ru": "✅ Язык обновлён!",
        "uz": "✅ Til o‘zgartirildi!"
    },
    "profile_vocab_title": {
    "en": "📚 Your vocabulary lists:",
    "ru": "📚 Ваши списки слов:",
    "uz": "📚 Sizning lug‘at ro‘yxatlaringiz:"
    },

"profile_vocab_empty": {
    "en": "You don’t have any vocabulary lists yet.",
    "ru": "У вас пока нет списков слов.",
    "uz": "Sizda hali lug‘at ro‘yxatlari yo‘q."
},

    "quiz_limit": {
        "en": "⏳ You have already answered today's questions. Come back tomorrow!",
        "ru": "⏳ Вы уже отвечали на вопросы сегодня. Возвращайтесь завтра!",
        "uz": "⏳ Bugungi savollarga javob berdingiz. Ertaga qaytib keling!"
    },
    "quiz_invite_friend": {
        "en": "🎁 <b>Want more points?</b>\nInvite a friend and get <b>50 points</b> instantly!\nYour link: <code>{ref_link}</code>",
        "ru": "🎁 <b>Хотите больше очков?</b>\nПригласите друга и получите <b>50 очков</b> сразу!\nВаша ссылка: <code>{ref_link}</code>",
        "uz": "🎁 <b>Ko'proq ball xohlaysizmi?</b>\nDo'stingizni taklif qiling va darhol <b>50 ball</b> oling!\nSizning havolangiz: <code>{ref_link}</code>"
    },
    "quiz_correct": {
        "en": "✅ Correct! +10 points.",
        "ru": "✅ Правильно! +10 очков.",
        "uz": "✅ To'g'ri! +10 ball."
    },
    "quiz_wrong": {
        "en": "❌ Wrong. The correct answer was: {correct}",
        "ru": "❌ Неверно. Правильный ответ: {correct}",
        "uz": "❌ Noto'g'ri. To'g'ri javob: {correct}"
    },
    "quiz_preparing": {
        "en": "🛠 Questions are being prepared. Try again later!",
        "ru": "🛠 Вопросы подготавливаются. Попробуйте позже!",
        "uz": "🛠 Savollar tayyorlanmoqda. Keyinroq urinib ko'ring!"
    },
    "new_ref_notification": {
        "en": "🎁 +25 points! Someone joined using your link!",
        "ru": "🎁 +25 очков! Кто-то зашел по вашей ссылке!",
        "uz": "🎁 +25 ball! Kimdir sizning havolangiz orqali kirdi!"
    },
    # =========================
    # GRAMMAR TEXTS
    # =========================
    "grammar_menu": {
        "en": "📖 **Grammar Checker**\nSend me any English text, and I will correct the mistakes!",
        "ru": "📖 **Проверка грамматики**\nПришлите любой текст на английском, и я исправлю ошибки!",
        "uz": "📖 **Grammatika tekshiruvi**\nMenga ingliz tilidagi matn yuboring, men xatolarni tuzatib beraman!"
    },
    "grammar_short": {
        "en": "❌ Text is too short!",
        "ru": "❌ Текст слишком короткий!",
        "uz": "❌ Matn juda qisqa!"
    },
    "grammar_not_english": {
        "en": "❌ Please send text in English only.",
        "ru": "❌ Пожалуйста, отправляйте текст только на английском.",
        "uz": "❌ Iltimos, faqat ingliz tilida matn yuboring."
    },
    "grammar_perfect": {
        "en": "✅ Your grammar is perfect!",
        "ru": "✅ Ваша грамматика идеальна!",
        "uz": "✅ Grammatikangiz mukammal!"
    },
    "grammar_result": {
        "en": "🔍 **Analysis:**\n\n✅ **Corrected:**\n_{corrected}_\n\n❌ **Errors found:** {count}",
        "ru": "🔍 **Анализ:**\n\n✅ **Исправлено:**\n_{corrected}_\n\n❌ **Найдено ошибок:** {count}",
        "uz": "🔍 **Tahlil:**\n\n✅ **Tuzatilgan variant:**\n_{corrected}_\n\n❌ **Xatolar soni:** {count}"
    },
    "grammar_too_long": {
        "en": "⚠️ Text is too long! Please send less than 1000 characters.",
        "ru": "⚠️ Текст слишком длинный! Пожалуйста, пришлите текст короче 1000 символов.",
        "uz": "⚠️ Matn juda uzun! Iltimos, 1000 tadan kamroq belgi yuboring."
    },
}

# =========================
# VOCAB TEXTS
# =========================

TEXTS["vocab"] = {
    "delete_word": {
    "en": "🗑 Delete word",
    "ru": "🗑 Удалить слово",
    "uz": "🗑 So‘zni o‘chirish"
},
"choose_word_to_delete": {
    "en": "Select a word to delete:",
    "ru": "Выберите слово для удаления:",
    "uz": "O‘chirish uchun so‘zni tanlang:"
},
"word_deleted": {
    "en": "✅ Word deleted successfully.",
    "ru": "✅ Слово удалено.",
    "uz": "✅ So‘z o‘chirildi."
},
    "tap_to_reveal": {
        "en": "👆 Tap to reveal the answer: ",
        "ru": "👆 Нажмите, чтобы увидеть ответ: ",
        "uz": "👆 Javobni ko‘rish uchun bosing: "
    },
    "menu": {
        "en": "📚 Vocabulary trainer\n\nWhat do you want to do?",
        "ru": "📚 Тренировка слов\n\nЧто вы хотите сделать?",
        "uz": "📚 So‘zlar mashqi\n\nNima qilmoqchisiz?"
    },
    "create_list": {
        "en": "Give the name for the list.",
        "ru": "Введите название списка.",
        "uz": "Ro‘yxat nomini kiriting."
    },
    "list_created": {
        "en": "✅ List \"{list_name}\" created!\n\nLet's add some words.",
        "ru": "✅ Список \"{list_name}\" создан!\n\nДобавим слова.",
        "uz": "✅ \"{list_name}\" ro‘yxati yaratildi!\n\nSo‘zlar qo‘shamiz."
    },
    "no_lists": {
        "en": "You don't have any vocabulary lists yet.",
        "ru": "У вас пока нет списков слов.",
        "uz": "Sizda hali lug‘at ro‘yxatlari yo‘q."
    },
    "all_lists": {
        "en": "📂 Your vocabulary lists:",
        "ru": "📂 Ваши списки слов:",
        "uz": "📂 Sizning lug‘at ro‘yxatlaringiz:"
    },
    "list_title": {
        "en": "📘 List:",
        "ru": "📘 Список:",
        "uz": "📘 Ro‘yxat:"
    },
    "empty_list": {
        "en": "This list is empty.",
        "ru": "Этот список пуст.",
        "uz": "Bu ro‘yxat bo‘sh."
    },
    "send_words": {
        "en": "Send your words in this format:\n\n<pre> word - meaning;\n word - meaning;</pre>",
        "ru": "Отправьте слова в формате:\n\n<pre>слово - значение;\nслово - значение;</pre>",
        "uz": "So‘zlarni shu formatda yuboring:\n\n<pre>so‘z - ma'no;\nso‘z - ma'no;</pre>"
    },
    "word_added": {
        "en": "✅ Word(s) added successfully.",
        "ru": "✅ Слово(а) успешно добавлено.",
        "uz": "✅ So‘z(lar) muvaffaqiyatli qo‘shildi."
    },
    "choose_mode": {
        "en": "✅ Words saved. Choose mode:",
        "ru": "✅ Слова сохранены. Выберите режим:",
        "uz": "✅ So‘zlar saqlandi. Rejimni tanlang:"
    },
    "word": {
        "en": "Word:\n",
        "ru": "Слово:\n",
        "uz": "So‘z:\n"
    },
    "meaning": {
        "en": "Meaning:\n",
        "ru": "Значение:\n",
        "uz": "Ma'no:\n"
    },
    "stopped": {
        "en": "Training stopped.",
        "ru": "Тренировка остановлена.",
        "uz": "Mashq to‘xtatildi."
    },
    "wrong_input": {
        "en": "❗ Wrong format.\n\nPlease send words like this:\n<pre>word - meaning;\nword - meaning;</pre>",
        "ru": "❗ Неверный формат.\n\nОтправьте слова так:\n<pre>слово - значение;\nслово - значение;</pre>",
        "uz": "❗ Noto‘g‘ri format.\n\nSo‘zlarni quyidagicha yuboring:\n<pre>so‘z - ma'no;\n> so‘z - ma'no;</pre>"
    },
    "parse_error": {
        "en": "❗ I couldn't find any valid word pairs.\n\nExample:\n<pre>book - kitob;</pre>",
        "ru": "❗ Не удалось найти корректные пары слов.\n\nПример:\n<pre>book - книга;</pre>",
        "uz": "❗ To‘g‘ri so‘z juftliklari topilmadi.\n\nMisol:\n<pre>book - kitob;</pre>"
    },
    "add_word": {
    "en": "➕ Add new word",
    "ru": "➕ Добавить слово",
    "uz": "➕ Yangi so‘z qo‘shish"
    },
    "start_learning": {
    "en": "▶️ Start learning",
    "ru": "▶️ Начать обучение",
    "uz": "▶️ O‘rganishni boshlash"
    },
        "send_number": {
        "en": "Send the number of the word you want to delete 👇",
        "ru": "Отправьте номер слова, которое хотите удалить 👇",
        "uz": "O‘chirmoqchi bo‘lgan so‘z raqamini yuboring 👇"
    },
    "wrong_choice": {
        "en": "❌ Wrong choice. Please try again.",
        "ru": "❌ Неверный выбор. Пожалуйста, попробуйте снова.",
        "uz": "❌ Noto‘g‘ri tanlov. Iltimos, qayta urinib ko‘ring."
    },
    "choose_word_to_delete_title": {
    "en": "🗑 <b>Choose a word to delete</b>\n\n",
    "ru": "🗑 <b>Выберите слово для удаления</b>\n\n",
    "uz": "🗑 <b>O‘chirish uchun so‘zni tanlang</b>\n\n"
    },
    "page": {
        "en": "Page", 
        "ru": "Страница", 
        "uz": "Sahifa"
    },
    "list_imported": {
        "en": "✅ List <b>{list_name}</b> has been added to your collection!",
        "ru": "✅ Список <b>{list_name}</b> успешно добавлен в вашу коллекцию!",
        "uz": "✅ <b>{list_name}</b> ro‘yxati sizning to‘plamingizga qo‘shildi!"
    },
    "share_link": {
        "en": "🔗 <b>Share this list!</b>\n\nYour friends can add this list to their vocabulary by clicking the link below:\n\n<code>{link}</code>",
        "ru": "🔗 <b>Поделитесь списком!</b>\n\nВаши друзья смогут добавить этот список себе, перейдя по ссылке:\n\n<code>{link}</code>",
        "uz": "🔗 <b>Ro‘yxatni ulashing!</b>\n\nDo‘stlaringiz ushbu havolaga bosib, ro‘yxatni o‘zlariga qo‘shib olishlari mumkin:\n\n<code>{link}</code>"
    },
}

TEXTS["buttons"] = {
    "create_list": {
        "en": "➕ Create new vocabulary list",
        "ru": "➕ Создать новый список",
        "uz": "➕ Yangi lug‘at ro‘yxati"
    },
    "see_lists": {
        "en": "📂 See all vocab lists",
        "ru": "📂 Посмотреть списки",
        "uz": "📂 Barcha ro‘yxatlar"
    },
    "see_words": {
        "en": "📂 See all vocab words",
        "ru": "📂 Посмотреть список всех слов",
        "uz": "📂 Barcha soz'larni ko'rish"
    },
    "add_word": {
        "en": "➕ Add new word",
        "ru": "➕ Добавить слово",
        "uz": "➕ Yangi so‘z"
    },
    "start_learning": {
        "en": "▶️ Start learning",
        "ru": "▶️ Начать обучение",
        "uz": "▶️ O‘rganishni boshlash"
    },
    "mode_wm": {
        "en": "Word → Meaning",
        "ru": "Слово → Значение",
        "uz": "So‘z → Ma'no"
    },
    "mode_mw": {
        "en": "Meaning → Word",
        "ru": "Значение → Слово",
        "uz": "Ma'no → So‘z"
    },
    "mode_random": {
        "en": "🔀 Random",
        "ru": "🔀 Случайно",
        "uz": "🔀 Tasodifiy"
    },
    "show_answer": {
        "en": "👀 Show answer",
        "ru": "👀 Показать ответ",
        "uz": "👀 Javobni ko‘rish"
    },
    "next": {
        "en": "➡️ Next word",
        "ru": "➡️ Следующее слово",
        "uz": "➡️ Keyingi so‘z"
    },
    "stop": {
        "en": "⏹ Stop learning",
        "ru": "⏹ Остановить",
        "uz": "⏹ To‘xtatish"
    },
    "back": {
        "en": "⬅️ Back",
        "ru": "⬅️ Назад",
        "uz": "⬅️ Orqaga"
    },
    "cancel": {
        "en": "Cancel",
        "ru": "Отмена",
        "uz": "Bekor qilish"
    },
    "delete_word": {
    "en": "🗑 Delete word",
    "ru": "🗑 Удалить слово",
    "uz": "🗑 So‘zni o‘chirish"
    },
    "next_page": {"en": "Next ➡️", "ru": "Вперед ➡️", "uz": "Keyingisi ➡️"},
    "prev_page": {"en": "⬅️ Back", "ru": "⬅️ Назад", "uz": "Oldingisi ⬅️"},
    "share_list": {
        "en": "📢 Share List",
        "ru": "📢 Поделиться",
        "uz": "📢 Ulashish"
    },
}
TEXTS["about"] = {
    "en": (
        "<b>📘 English Map Bot</b>\n\n"
        "Your personal assistant for learning English! Practice every day and track your progress.\n\n"
        "<b>✨ Features:</b>\n"
        "• <b>Level Test:</b> Find out your English level (A1-C2).\n"
        "• <b>Daily Quiz:</b> 2 new tasks every 24 hours (+20 pts).\n"
        "• <b>Vocabulary:</b> Save and learn words using spoilers.\n"
        "• <b>Leaderboard:</b> Compete with others! Reset on the 1st of each month.\n\n"
        
        "<b>🧠 Commands:</b>\n"
        "• /test — Check your level\n"
        "• /quiz — Daily tasks\n"
        "• /vocab — Personal dictionary\n"
        "• /profile — Stats & Top-3\n\n"
        
        "<b>🎁 Bonus:</b>\n"
        "Invite friends and get <b>+25 points</b> for each!\n\n"
        "Made with ❤️ to help you learn better."
    ),

    "ru": (
        "<b>📘 English Map Bot</b>\n\n"
        "Ваш личный помощник в изучении английского! Практикуйтесь каждый день и следите за прогрессом.\n\n"
        "<b>✨ Возможности:</b>\n"
        "• <b>Тест уровня:</b> Узнайте свой уровень (от A1 до C2).\n"
        "• <b>Daily Quiz:</b> 2 новых задания каждые 24 часа (+20 баллов).\n"
        "• <b>Словарь:</b> Сохраняйте и учите слова через спойлеры.\n"
        "• <b>Рейтинг:</b> Соревнуйтесь! Обнуление 1-го числа каждого месяца.\n\n"

        "<b>🧠 Команды:</b>\n"
        "• /test — Проверить уровень\n"
        "• /quiz — Ежедневные задания\n"
        "• /vocab — Личный словарь\n"
        "• /profile — Статистика и ТОП-3\n\n"
        
        "<b>🎁 Бонус:</b>\n"
        "Приглашайте друзей и получайте <b>+25 баллов</b> за каждого!\n\n"
        "Сделано с ❤️, чтобы помочь вам учиться лучше."
    ),

    "uz": (
        "<b>📘 English Map Bot</b>\n\n"
        "Ingliz tilini o'rganishda sizning shaxsiy yordamchingiz! Har kuni mashq qiling va natijangizni kuzating.\n\n"
        "<b>✨ Imkoniyatlar:</b>\n"
        "• <b>Daraja testi:</b> Ingliz tili darajangizni aniqlang (A1-C2).\n"
        "• <b>Daily Quiz:</b> Har 24 soatda 2 ta yangi vazifa (+20 ball).\n"
        "• <b>Lug'at:</b> So'zlarni saqlang va yashirin javoblar orqali o'rganing.\n"
        "• <b>Reyting:</b> Har oyning 1-sanasida ballar yangilanadi.\n\n"

        "<b>🧠 Buyruqlar:</b>\n"
        "• /test — Darajani aniqlash\n"
        "• /quiz — Kunlik vazifalar\n"
        "• /vocab — Shaxsiy lug'at\n"
        "• /profile — Statistika va TOP-3\n\n"
        
        "<b>🎁 Bonus:</b>\n"
        "Do'stlarni taklif qiling va har biri uchun <b>+25 ball</b> oling!\n\n"
        "Yaxshiroq o'rganishingiz uchun ❤️ bilan yaratildi."
    )
}
"""
TEXTS["about"] = {
    "en": (
        "<b>📘 English Map Bot</b>\n\n"
        "Learn English & compete for prizes! ⭐️\n\n"
        "<b>✨ Features:</b>\n"
        "• <b>Level Test:</b> Find your level (A1-C2).\n"
        "• <b>Daily Quiz:</b> 2 tasks every 24h (+20 pts).\n"
        "• <b>Vocabulary:</b> Your personal dictionary.\n"
        "• <b>Leaderboard:</b> Reset on the 1st day of each month.\n\n"

        "<b>🏆 Monthly Prizes (Telegram Stars):</b>\n"
        "🥇 <b>1st:</b> (Gap to 2nd) + 50 ⭐️\n"
        "🥈 <b>2nd:</b> (Gap to 3rd) + 30 ⭐️\n"
        "🥉 <b>3rd:</b> (Gap to 4th) + 10 ⭐️\n"
        "<i>More gap = More Stars!</i>\n\n"

        "<b>🧠 Commands:</b>\n"
        "/test, /quiz, /vocab, /profile\n\n"
        "<b>🎁 Bonus:</b> Invite friends for <b>+25 pts</b>!"
    ),

    "ru": (
        "<b>📘 English Map Bot</b>\n\n"
        "Учи английский и выигрывай призы! ⭐️\n\n"
        "<b>✨ Возможности:</b>\n"
        "• <b>Тест:</b> Узнай свой уровень (A1-C2).\n"
        "• <b>Квиз:</b> 2 задания каждые 24ч (+20 баллов).\n"
        "• <b>Словарь:</b> Личный список слов.\n"
        "• <b>Рейтинг:</b> Обнуление 1-го числа месяца.\n\n"

        "<b>🏆 Призы месяца (Telegram Stars):</b>\n"
        "🥇 <b>1 место:</b> (Отрыв от 2-го) + 50 ⭐️\n"
        "🥈 <b>2 место:</b> (Отрыв от 3-го) + 30 ⭐️\n"
        "🥉 <b>3 место:</b> (Отрыв от 4-го) + 10 ⭐️\n"
        "<i>Больше отрыв — больше Звезд!</i>\n\n"

        "<b>🧠 Команды:</b>\n"
        "/test, /quiz, /vocab, /profile\n\n"
        "<b>🎁 Бонус:</b> Зови друзей и получай <b>+25 баллов</b>!"
    ),

    "uz": (
        "<b>📘 English Map Bot</b>\n\n"
        "Ingliz tilini o'rganing va yuting! ⭐️\n\n"
        "<b>✨ Imkoniyatlar:</b>\n"
        "• <b>Test:</b> Darajangizni aniqlang (A1-C2).\n"
        "• <b>Quiz:</b> Har 24 soatda 2 ta vazifa (+20 ball).\n"
        "• <b>Lug'at:</b> Shaxsiy so'zlar ro'yxati.\n"
        "• <b>Reyting:</b> Har oyning 1-sanasida yangilanadi.\n\n"

        "<b>🏆 Oylik sovg'alar (Telegram Stars):</b>\n"
        "🥇 <b>1-o'rin:</b> (2-o'rindan farq) + 50 ⭐️\n"
        "🥈 <b>2-o'rin:</b> (3-o'rindan farq) + 30 ⭐️\n"
        "🥉 <b>3-o'rin:</b> (4-o'rindan farq) + 10 ⭐️\n"
        "<i>Farq qancha katta bo'lsa, shuncha ko'p Yulduz!</i>\n\n"

        "<b>🧠 Buyruqlar:</b>\n"
        "/test, /quiz, /vocab, /profile\n\n"
        "<b>🎁 Bonus:</b> Do'stlarni taklif qiling: <b>+25 ball</b>!"
    )
}
"""
# texts.py

TEXTS["level_up_bonus"] = {
    "ru": "\n\n🎉 **Уровень повышен!** Вы получили бонус **+100 очков**!",
    "en": "\n\n🎉 **Level Up!** You've earned a **+100 points** bonus!",
    "uz": "\n\n🎉 **Daraja ko'tarildi!** Sizga **+100 ball** bonus berildi!"
}
# texts.py

TEXTS["profile_rank"] = {
    "ru": "🏆 **Топ игроков:**\n{top_list}\n"
          "-------------------\n"
          "Ваше место в рейтинге: **#{rank}**",
    "en": "🏆 **Top Players:**\n{top_list}\n"
          "-------------------\n"
          "Your rank: **#{rank}**",
    "uz": "🏆 **Top foydalanuvchilar:**\n{top_list}\n"
          "-------------------\n"
          "Sizning reytingingiz: **#{rank}**"
}
TEXTS["profile_rank_label"] = {
    "ru": "Место в рейтинге",
    "en": "Global Rank",
    "uz": "Reytingdagi o'rningiz"
}
TEXTS["profile_you"] = {
    "ru": "Вы",
    "en": "You",
    "uz": "Siz"
}
TEXTS["profile_point"] = {
    "ru": "очко",
    "en": "points",
    "uz": "ball"
}
TEXTS["share_message"] = {
    "ru": "Привет! Учу английский в этом боте. Заходи, тут крутые квизы и словари!",
    "en": "Hi! I'm learning English with this bot. Join me for cool quizzes and vocabulary!",
    "uz": "Salom! Men ushbu botda ingliz tilini o'rganyapman. Senga ham tavsiya qilaman!"
}
TEXTS["share_button"] = {
    "ru": "🚀 Поделиться с другом",
    "en": "🚀 Share with a friend",
    "uz": "🚀 Do'stlarga ulashish"
}
TEXTS["quiz_invite_friend"] = {
    "ru": "🎁 Хотите больше баллов?\nПригласите друга и получите сразу 25 баллов!",
    "en": "🎁 Want more points?\nInvite a friend and get 25 points immediately!",
    "uz": "🎁 Ko'proq ball xohlaysizmi?\nDo'stingizni taklif qiling va darhol 25 ball oling!"
}
TEXTS["quiz_step"] = {
    "ru": "<b>Вопрос №{step}</b> из 2\n\n{question}",
    "en": "<b>Question #{step}</b> of 2\n\n{question}",
    "uz": "<b>Savol №{step}</b> (2 tadan)\n\n{question}"
}

TEXTS["quiz_final_score"] = {
    "ru": "🏁 <b>Квиз завершен!</b>\n\nВы заработали: <b>{points} {p_text}</b>.\nПриходите завтра!",
    "en": "🏁 <b>Quiz finished!</b>\n\nYou earned: <b>{points} {p_text}</b>.\nCome back tomorrow!",
    "uz": "🏁 <b>Kviz tugadi!</b>\n\nSiz <b>{points} {p_text}</b> to'pladingiz.\nErtaga yana kuting!"
}
TEXTS["new_season_notification"] = {
    "ru": (
        "🏁 <b>Новый сезон начался!</b>\n\n"
        "🏆 <b>Победители прошлого месяца:</b>\n{winners}\n\n"
        "Все баллы обнулены. Теперь у каждого есть шанс занять 1-е место в этом месяце! Удачи! 🚀"
    ),
    "en": (
        "🏁 <b>A new season has started!</b>\n\n"
        "🏆 <b>Last month winners:</b>\n{winners}\n\n"
        "All points have been reset. Now everyone has a chance to take 1st place this month! Good luck! 🚀"
    ),
    "uz": (
        "🏁 <b>Yangi mavsum boshlandi!</b>\n\n"
        "🏆 <b>O'tgan oy g'oliblar:</b>\n{winners}\n\n"
        "Barcha ballar nolga tushirildi. Endi har kimda shu oyda 1-o'rinni egallash imkoniyati bor! Omad! 🚀"
    )
}

TEXTS["season_info"] = {
    "ru": "\n<i>📊 Баллы обновляются 1-го числа каждого месяца.</i>",
    "en": "\n<i>📊 Points are reset on the 1st of every month.</i>",
    "uz": "\n<i>📊 Ballar har oyning 1-sanasida yangilanadi.</i>"
}
TEXTS["buttons"]["unlearned_only"] = {"en": "📖 Unlearned", "ru": "📖 Невыученные", "uz": "📖 O'rganilmagan"}
TEXTS["buttons"]["all_words"] = {"en": "📚 All words", "ru": "📚 Все слова", "uz": "📚 Barcha so'zlar"}
TEXTS["buttons"]["learned"] = {"en": "✅ Learned", "ru": "✅ Выучено", "uz": "✅ O'rgandim"}

TEXTS["vocab"]["choose_filter"] = {
    "en": "What do you want to practice?",
    "ru": "Что вы хотите практиковать?",
    "uz": "Nimani mashq qilmoqchisiz?"
}
TEXTS["buttons"]["unlearned"] = {"en": "❌ Unlearned", "ru": "❌ Не выучено", "uz": "❌ O'rganilmadi"}

TEXTS["feedback_intro"] = {
    "en": "💬 <b>We value your opinion!</b>\nWould you like to leave a review or see what others think?",
    "ru": "💬 <b>Нам важно ваше мнение!</b>\nХотите оставить отзыв или посмотреть, что думают другие?",
    "uz": "💬 <b>Sizning fikringiz biz uchun muhim!</b>\nFikr qoldirishni yoki boshqalar nima deb yozganini ko'rishni xohlaysizmi?"
}

TEXTS["feedback_buttons"] = {
    "leave_public": {"en": "✍️ Public Review", "ru": "✍️ Публичный отзыв", "uz": "✍️ Umumiy fikr"},
    "leave_private": {"en": "✉️ Message Owner", "ru": "✉️ Владельцу (приватно)", "uz": "✉️ Egasi uchun (maxfiy)"},
    "view_reviews": {"en": "📜 View Reviews", "ru": "📜 Все отзывы", "uz": "📜 Barcha fikrlar"}
}
TEXTS["buttons"].update({
    "delete_list": {"ru": "🗑 Удалить список", "uz": "🗑 Ro'yxatni o'chirish", "en": "🗑 Delete list"},
    "confirm_yes": {"ru": "✅ Да, удалить", "uz": "✅ Ha, o'chirish", "en": "✅ Yes, delete"},
    "confirm_no": {"ru": "❌ Отмена", "uz": "❌ Bekor qilish", "en": "❌ Cancel"}
})
TEXTS["vocab"].update({
    "confirm_delete": {
        "ru": "⚠️ Вы уверены, что хотите удалить список <b>{}</b>? Все слова в нем исчезнут!",
        "uz": "⚠️ <b>{}</b> ro'yxatini o'chirmoqchimisiz? Ichidagi barcha so'zlar o'chib ketadi!",
        "en": "⚠️ Are you sure you want to delete <b>{}</b>? All words in it will be lost!"
    },
    "list_deleted": {
        "ru": "🗑 Список успешно удален!",
        "uz": "🗑 Ro'yxat muvaffaqiyatli o'chirildi!",
        "en": "🗑 List deleted successfully!"
    }
})