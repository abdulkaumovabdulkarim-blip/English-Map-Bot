# storage.py

from db import get_connection

# --------------------------
# LANGUAGE
# --------------------------

def set_user_lang(user_id: int, lang: str):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO users (user_id, lang)
    VALUES (?, ?)
    ON CONFLICT(user_id)
    DO UPDATE SET lang = excluded.lang
    """, (user_id, lang))

    conn.commit()
    conn.close()


def get_user_lang(user_id: int) -> str:
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT lang FROM users WHERE user_id = ?", (user_id,))
    row = cur.fetchone()
    conn.close()

    return row[0] if row else "en"


# --------------------------
# LEVEL
# --------------------------

def set_user_level(user_id: int, level: str):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO users (user_id, level)
    VALUES (?, ?)
    ON CONFLICT(user_id)
    DO UPDATE SET level = excluded.level
    """, (user_id, level))

    conn.commit()
    conn.close()


def get_user_level(user_id: int):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT level FROM users WHERE user_id = ?", (user_id,))
    row = cur.fetchone()
    conn.close()

    return row[0] if row else None

# --------------------------
# VOCAB (SQLite)
# --------------------------

def add_vocab_word(user_id: int, list_name: str, word: str, meaning: str):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO vocab_lists (user_id, list_name, word, meaning)
    VALUES (?, ?, ?, ?)
    """, (user_id, list_name, word, meaning))

    conn.commit()
    conn.close()


def get_vocab_lists(user_id: int):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT DISTINCT list_name
    FROM vocab_lists
    WHERE user_id = ?
    """, (user_id,))

    rows = cur.fetchall()
    conn.close()

    return [r[0] for r in rows]


def get_vocab_words(user_id: int, list_name: str):
    conn = get_connection()
    cur = conn.cursor()

    # Добавляем is_learned в выборку
    cur.execute("""
    SELECT id, word, meaning, is_learned
    FROM vocab_lists
    WHERE user_id = ? AND list_name = ?
    ORDER BY id
    """, (user_id, list_name))

    rows = cur.fetchall()
    conn.close()

    return rows  # Теперь возвращает [(id, word, meaning, is_learned)]

def set_word_learned_status(word_id: int, status: int):
    """Обновляет статус слова: 1 — выучено, 0 — нет"""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE vocab_lists SET is_learned = ? WHERE id = ?", (status, word_id))
    conn.commit()
    conn.close()

def clone_list_by_name(list_name: str, new_user_id: int):
    # Используем твой стандартный способ подключения
    conn = get_connection()
    cur = conn.cursor()
    
    # 1. Исправлено: ищем в таблице vocab_lists (как в твоем add_vocab_word)
    # И берем колонку meaning вместо translation
    cur.execute("""
        SELECT word, meaning 
        FROM vocab_lists 
        WHERE list_name = ? 
        LIMIT 100
    """, (list_name,))
    
    words = cur.fetchall()
    
    if not words:
        conn.close()
        return False
        
    # 2. Записываем их новому пользователю
    for word, meaning in words:
        # Используем INSERT OR IGNORE, чтобы не было дублей
        # Таблица: vocab_lists, Колонки: user_id, list_name, word, meaning, is_learned
        cur.execute("""
            INSERT OR IGNORE INTO vocab_lists (user_id, list_name, word, meaning, is_learned) 
            VALUES (?, ?, ?, ?, 0)
        """, (new_user_id, list_name, word, meaning))
        
    conn.commit()
    conn.close()
    return True

def delete_vocab_word(user_id: int, list_name: str, word: str):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    DELETE FROM vocab_lists
    WHERE user_id = ? AND list_name = ? AND word = ?
    """, (user_id, list_name, word))

    conn.commit()
    conn.close()

def delete_vocab_word_by_id(word_id: int):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM vocab_lists WHERE id = ?",
        (word_id,)
    )

    conn.commit()
    conn.close()

def delete_entire_list(user_id, list_name):
    """Удаляет весь список со всеми словами для конкретного пользователя"""
    # ВАЖНО: используем твою общую функцию подключения из db.py
    conn = get_connection() 
    cursor = conn.cursor()
    try:
        cursor.execute(
            "DELETE FROM vocab_lists WHERE user_id = ? AND list_name = ?", 
            (user_id, list_name)
        )
        conn.commit()
        print(f"--- БАЗА: Список '{list_name}' удален из english_map.db ---")
    except Exception as e:
        print(f"Ошибка при удалении списка: {e}")
    finally:
        conn.close()

# storage.py

def register_or_get_user(user_id: int, referrer_id: int = None):
    conn = get_connection()
    cur = conn.cursor()
    
    cur.execute("SELECT user_id FROM users WHERE user_id = ?", (user_id,))
    user = cur.fetchone()
    
    if not user:
        # Регистрация нового пользователя — баллы строго 0
        cur.execute(
            "INSERT INTO users (user_id, referred_by, points) VALUES (?, ?, 0)",
            (user_id, referrer_id)
        )
        conn.commit()
        conn.close()
        
        # Мы просто возвращаем ID пригласившего. 
        # Очки начислит start_bot.py (там у тебя это уже написано)
        return referrer_id 
    
    conn.close()
    return None

def get_all_users_with_lang():
    """Получает ID и язык всех пользователей для рассылки уведомлений"""
    conn = get_connection()
    cur = conn.cursor()
    # Мы берем два столбца: user_id и lang
    cur.execute("SELECT user_id, lang FROM users")
    rows = cur.fetchall()
    conn.close()
    return rows  # Возвращает список кортежей [(123, 'ru'), (456, 'en'), ...]

# storage.py

def add_points(user_id, amount):
    conn = get_connection() # Важно: используем общую связь из db.py
    try:
        cur = conn.cursor()
        # 1. Берем текущие данные
        cur.execute("SELECT points, level FROM users WHERE user_id = ?", (user_id,))
        row = cur.fetchone()
        if not row: return False
        
        points = row[0] if row[0] is not None else 0
        current_level = row[1] if row[1] else "A1"
        new_points = points + amount
        
        # 2. Шкала уровней: сколько нужно очков для каждого
        # Можешь поменять цифры под себя
        thresholds = [
            (2000, "C2"), (1500, "C1"), (1000, "B2"), 
            (600, "B1"), (300, "A2"), (0, "A1")
        ]
        
        new_level = "A1"
        for thresh, lvl in thresholds:
            if new_points >= thresh:
                new_level = lvl
                break

        # 3. Проверка на повышение (Level Up)
        leveled_up = False
        ranks = ["A1", "A2", "B1", "B2", "C1", "C2"]
        # Если новый уровень выше по списку, чем старый
        if ranks.index(new_level) > ranks.index(current_level):
            leveled_up = True
            new_points += 100 # БОНУС!

        # 4. Сохраняем
        cur.execute("UPDATE users SET points = ?, level = ? WHERE user_id = ?", 
                    (new_points, new_level, user_id))
        conn.commit()
        return leveled_up # Вернет True, если уровень вырос
    finally:
        conn.close()

def get_profile_data(user_id: int):
    """Получает все данные для профиля одним запросом"""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT points, level, lang FROM users WHERE user_id = ?", (user_id,))
    row = cur.fetchone()
    conn.close()
    return row if row else (0, "N/A", "en")

def get_leaderboard_data(user_id: int):
    conn = get_connection()
    cur = conn.cursor()
    
    # 1. Получаем ТОП-3 (только тех, у кого больше 0 очков)
    cur.execute("""
        SELECT user_id, points FROM users 
        WHERE points > 0 
        ORDER BY points DESC LIMIT 3
    """)
    top_3 = cur.fetchall() # Вернет список кортежей [(id, pts), (id, pts)...]
    
    # 2. Узнаем место текущего пользователя
    # Считаем, сколько людей имеют больше очков, чем он + 1
    cur.execute("""
        SELECT COUNT(*) + 1 FROM users 
        WHERE points > (SELECT points FROM users WHERE user_id = ?)
    """, (user_id,))
    user_rank = cur.fetchone()[0]
    
    conn.close()
    return top_3, user_rank

def get_daily_questions():
    conn = get_connection()
    cur = conn.cursor()
    # Берем 2 вопроса, которые были добавлены раньше всего (по ID)
    cur.execute("""
        SELECT id, question, option_a, option_b, option_c, correct_option 
        FROM daily_quiz 
        ORDER BY id ASC LIMIT 2
    """)
    rows = cur.fetchall()
    conn.close()
    return rows

def reset_all_points():
    """Обнуляет баллы всех пользователей для нового сезона"""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE users SET points = 0")
    conn.commit()
    conn.close()
    print("🚀 Все баллы пользователей были обнулены для нового месяца!")

def get_top_users(limit=4):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT user_id, full_name, points 
        FROM users 
        ORDER BY points DESC 
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows

# В storage.py или там, где регистрация
def register_user(user_id, full_name):
    conn = get_connection()
    cur = conn.cursor()
    # Сохраняем ID и Имя. Если пользователь уже есть — обновляем его имя
    cur.execute("""
        INSERT INTO users (user_id, full_name) 
        VALUES (?, ?) 
        ON CONFLICT(user_id) DO UPDATE SET full_name = EXCLUDED.full_name
    """, (user_id, full_name))
    conn.commit()
    conn.close()

def update_user_name(user_id, full_name):
    conn = get_connection()
    cur = conn.cursor()
    # SQL-команда: Если юзер есть — обновить имя, если нет — создать запись
    cur.execute("""
        INSERT INTO users (user_id, full_name) 
        VALUES (?, ?) 
        ON CONFLICT(user_id) DO UPDATE SET full_name = EXCLUDED.full_name
    """, (user_id, full_name))
    conn.commit()
    conn.close()
# storage.py
# admin 

def add_daily_quiz(question, opt_a, opt_b, opt_c, correct):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO daily_quiz (question, option_a, option_b, option_c, correct_option)
        VALUES (?, ?, ?, ?, ?)
    """, (question, opt_a, opt_b, opt_c, correct))
    conn.commit()
    conn.close()

def get_total_users_count():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM users")
    count = cur.fetchone()[0]
    conn.close()
    return count

def get_all_user_ids():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT user_id FROM users")
    users = [row[0] for row in cur.fetchall()]
    conn.close()
    return users

def delete_all_quizzes():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM daily_quiz")
    cur.execute("DELETE FROM active_today") # ДОБАВЬ ЭТУ СТРОКУ
    cur.execute("DELETE FROM sqlite_sequence WHERE name='daily_quiz'")
    conn.commit()
    conn.close()

from datetime import datetime

def get_quizzes_for_today():
    conn = get_connection()
    cur = conn.cursor()
    today = datetime.now().strftime('%Y-%m-%d')

    # Проверяем, есть ли уже выбранные вопросы на сегодня
    cur.execute("SELECT q1_id, q2_id FROM active_today WHERE selection_date = ?", (today,))
    row = cur.fetchone()

    if row:
        # Если есть — просто берем их данные из daily_quiz
        cur.execute("SELECT id, question, option_a, option_b, option_c, correct_option FROM daily_quiz WHERE id IN (?, ?)", (row[0], row[1]))
        questions = cur.fetchall()
        conn.close()
        return questions
    else:
        # Если сегодня еще не выбирали (первый запуск за день)
        # 1. Берем 2 свежих вопроса
        cur.execute("SELECT id, question, option_a, option_b, option_c, correct_option FROM daily_quiz WHERE is_used = 0 LIMIT 2")
        fresh = cur.fetchall()
        
        if len(fresh) < 2:
            conn.close()
            return fresh # Если в базе мало вопросов

        # 2. Помечаем их как использованные
        q1_id, q2_id = fresh[0][0], fresh[1][0]
        cur.execute("UPDATE daily_quiz SET is_used = 1 WHERE id IN (?, ?)", (q1_id, q2_id))
        
        # 3. Сохраняем их в active_today
        cur.execute("INSERT OR REPLACE INTO active_today (id, q1_id, q2_id, selection_date) VALUES (1, ?, ?, ?)", (q1_id, q2_id, today))
        
        conn.commit()
        conn.close()
        return fresh

def get_two_fresh_quizzes():
    conn = get_connection()
    cur = conn.cursor()
    
    # Берем 2 вопроса, которые еще НИ РАЗУ не использовались
    cur.execute("""
        SELECT id, question, option_a, option_b, option_c, correct_option 
        FROM daily_quiz 
        WHERE is_used = 0 
        LIMIT 2
    """)
    questions = cur.fetchall()
    
    # Если вопросы нашлись, помечаем их как ИСПОЛЬЗОВАННЫЕ,
    # чтобы завтра они уже не попали в выборку.
    if questions:
        for q in questions:
            cur.execute("UPDATE daily_quiz SET is_used = 1 WHERE id = ?", (q[0],))
        conn.commit()
        
    conn.close()
    return questions