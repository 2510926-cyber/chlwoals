import streamlit as st

st.set_page_config(page_title="Mood Color App", layout="centered")

st.title("😊 오늘 기분 색 바꾸기 웹앱")

# 기분 선택
mood = st.selectbox(
    "오늘 기분을 선택하세요!",
    ["행복 😊", "평온 😌", "슬픔 😢", "화남 😡", "설렘 🤩"]
)

# 기분별 색상 매핑
mood_colors = {
    "행복 😊": "#FFF9C4",   # 밝은 노랑
    "평온 😌": "#C8E6C9",   # 연한 초록
    "슬픔 😢": "#BBDEFB",   # 연한 파랑
    "화남 😡": "#FFCDD2",   # 연한 빨강
    "설렘 🤩": "#F8BBD0",   # 연한 핑크
}

# 선택된 색상
selected_color = mood_colors[mood]

# CSS로 배경 색 변경
st.markdown(
    f"""
    <style>
    .stApp {{
        background-color: {selected_color};
    }}
    </style>
    """,
    unsafe_allow_html=True
)

st.write(f"### 현재 선택한 기분: **{mood}**")
