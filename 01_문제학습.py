import streamlit as st
from services.db import get_conn, init_db

init_db()

st.title("문제 학습")

conn = get_conn()
df = conn.execute("SELECT * FROM problems").fetchall()

student = st.text_input("이름")

if df:
    ids = [row[0] for row in df]
    pid = st.selectbox("문제 선택", ids)

    row = [r for r in df if r[0] == pid][0]

    st.write("문제:", row[3])

    ans = st.text_input("답 입력")

    if st.button("정답 확인"):
        correct = ans == row[4]
        st.write("정답:", row[4])
        st.write("해설:", row[5])

        conn.execute(
            "INSERT INTO logs (student, problem_id, user_answer, is_correct) VALUES (?, ?, ?, ?)",
            (student, pid, ans, int(correct))
        )
        conn.commit()
