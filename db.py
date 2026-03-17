import sqlite3
import os
import pandas as pd

DB_PATH = "data/app.db"


def get_conn():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DB_PATH, check_same_thread=False)


def init_db():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS problems (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        unit TEXT,
        level TEXT,
        question TEXT,
        answer TEXT,
        solution TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student TEXT,
        problem_id INTEGER,
        user_answer TEXT,
        is_correct INTEGER
    )
    """)

    conn.commit()
    conn.close()


def insert_sample():
    conn = get_conn()
    cur = conn.cursor()

    samples = [
        ("수열의 극한", "중", "수열 a_n의 극한값을 구하시오.", "2", "수열의 극한 성질을 이용한다."),
        ("미분법", "상", "함수 f(x)의 극값을 구하시오.", "3", "도함수를 구하고 증가감소를 조사한다."),
        ("적분법", "하", "정적분의 값을 구하시오.", "5", "미적분의 기본정리를 이용한다.")
    ]

    cur.executemany(
        "INSERT INTO problems (unit, level, question, answer, solution) VALUES (?, ?, ?, ?, ?)",
        samples
    )

    conn.commit()
    conn.close()


def insert_problem(unit, level, question, answer, solution):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO problems (unit, level, question, answer, solution) VALUES (?, ?, ?, ?, ?)",
        (unit, level, question, answer, solution)
    )

    conn.commit()
    conn.close()


def get_all_problems():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT * FROM problems ORDER BY id DESC")
    rows = cur.fetchall()

    conn.close()
    return rows


def insert_problems_from_csv(csv_file):
    df = pd.read_csv(csv_file)

    required_columns = ["unit", "level", "question", "answer", "solution"]
    for col in required_columns:
        if col not in df.columns:
            raise ValueError(f"CSV에 '{col}' 컬럼이 없습니다.")

    conn = get_conn()
    cur = conn.cursor()

    count = 0
    for _, row in df.iterrows():
        unit = str(row["unit"]).strip()
        level = str(row["level"]).strip()
        question = str(row["question"]).strip()
        answer = str(row["answer"]).strip()
        solution = str(row["solution"]).strip()

        cur.execute(
            "INSERT INTO problems (unit, level, question, answer, solution) VALUES (?, ?, ?, ?, ?)",
            (unit, level, question, answer, solution)
        )
        count += 1

    conn.commit()
    conn.close()

    return count