# db.py
import sqlite3

DB_NAME = "/data/english_map.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    # 1. Таблица пользователей
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        lang TEXT DEFAULT 'en',
        level TEXT,
        points INTEGER DEFAULT 0,
        referred_by INTEGER,
        last_quiz_date TEXT
    )
    """)

    # 2. Таблица ежедневных вопросов (Quiz)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS daily_quiz (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT,
        option_a TEXT,
        option_b TEXT,
        option_c TEXT,
        correct_option TEXT, 
        difficulty TEXT
    )
    """)

    # 3. ТАБЛИЦА СЛОВАРЯ (Добавлена колонка is_learned)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS vocab_lists (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        list_name TEXT,
        word TEXT,
        meaning TEXT,
        is_learned INTEGER DEFAULT 0
    )
    """)

    # Таблица отзывов
    cur.execute("""
    CREATE TABLE IF NOT EXISTS reviews (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        user_name TEXT,
        text TEXT,
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Таблица для хранения двух активных ID на сегодня
    cur.execute("""
    CREATE TABLE IF NOT EXISTS active_today (
        id INTEGER PRIMARY KEY CHECK (id = 1), -- Всегда одна строка
        q1_id INTEGER,
        q2_id INTEGER,
        selection_date TEXT
    )
    """)
    # --- ЗАПЛАТКА (для существующих баз) ---
    # Добавляем колонки в users, если их нет
    user_cols = [
        ("points", "INTEGER DEFAULT 0"),
        ("referred_by", "INTEGER"),
        ("last_quiz_date", "TEXT"),
        ("full_name", "TEXT")
    ]
    for col_name, col_type in user_cols:
        try:
            cur.execute(f"ALTER TABLE users ADD COLUMN {col_name} {col_type}")
        except sqlite3.OperationalError:
            pass

    # Добавляем is_learned в vocab_lists, если её нет
    try:
        cur.execute("ALTER TABLE vocab_lists ADD COLUMN is_learned INTEGER DEFAULT 0")
    except sqlite3.OperationalError:
        pass 

    try:
        cur.execute("ALTER TABLE daily_quiz ADD COLUMN is_used INTEGER DEFAULT 0")
    except sqlite3.OperationalError:
        pass

    conn.commit()
    conn.close()
    print("✅ База данных успешно инициализирована")

# --- ФУНКЦИИ ДЛЯ СЛОВАРЯ ---

def get_vocab_words(user_id: int, list_name: str):
    """Получает все слова из конкретного списка"""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, word, meaning, is_learned 
        FROM vocab_lists 
        WHERE user_id = ? AND list_name = ?
    """, (user_id, list_name))
    rows = cur.fetchall()
    conn.close()
    return rows

# --- ФУНКЦИИ ДЛЯ ОТЗЫВОВ ---

def add_review(user_id: int, user_name: str, text: str):
    """Сохраняет публичный отзыв в базу"""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO reviews (user_id, user_name, text) VALUES (?, ?, ?)",
        (user_id, user_name, text)
    )
    conn.commit()
    conn.close()

def get_latest_reviews(limit: int = 5):
    """Получает последние отзывы из базы"""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT user_name, text FROM reviews ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    rows = cur.fetchall()
    conn.close()
    return rows