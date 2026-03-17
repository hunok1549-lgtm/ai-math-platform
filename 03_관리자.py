import streamlit as st
from services.db import (
    init_db,
    insert_sample,
    insert_problem,
    get_all_problems,
    insert_problems_from_csv
)

init_db()

st.title("관리자 페이지")

st.subheader("1. 샘플 문제 넣기")
if st.button("샘플 문제 넣기"):
    insert_sample()
    st.success("샘플 문제가 저장되었습니다.")

st.divider()

st.subheader("2. 문제 직접 등록")

with st.form("problem_form"):
    unit = st.text_input("단원")
    level = st.selectbox("난이도", ["하", "중", "상"])
    question = st.text_area("문제")
    answer = st.text_input("정답")
    solution = st.text_area("해설")

    submitted = st.form_submit_button("문제 저장")

    if submitted:
        if unit and question and answer and solution:
            insert_problem(unit, level, question, answer, solution)
            st.success("문제가 저장되었습니다.")
        else:
            st.error("모든 항목을 입력하세요.")

st.divider()

st.subheader("3. CSV 파일 업로드")

uploaded_file = st.file_uploader("CSV 파일을 업로드하세요", type=["csv"])

if uploaded_file is not None:
    try:
        count = insert_problems_from_csv(uploaded_file)
        st.success(f"{count}개의 문제가 CSV에서 저장되었습니다.")
    except Exception as e:
        st.error(f"업로드 오류: {e}")

st.divider()

st.subheader("4. 등록된 문제 목록 보기")

rows = get_all_problems()

if rows:
    for row in rows:
        st.markdown(f"**문제번호:** {row[0]}")
        st.write(f"단원: {row[1]}")
        st.write(f"난이도: {row[2]}")
        st.write(f"문제: {row[3]}")
        st.write(f"정답: {row[4]}")
        st.write(f"해설: {row[5]}")
        st.write("---")
else:
    st.info("등록된 문제가 없습니다.")