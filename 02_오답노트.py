import streamlit as st
from services.db import get_conn

st.title("오답 노트")

name = st.text_input("이름")

if st.button("조회"):
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM logs WHERE student=?", (name,)
    ).fetchall()

    st.write(rows)
