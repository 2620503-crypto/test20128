import streamlit as st
import random

# 데이터 설정 (실제로는 JSON이나 CSV 파일로 확장 가능)
menu_data = {
    "한식": ["김치찌개", "비빔밥", "제육볶음", "된장찌개", "불고기"],
    "일식": ["돈카츠", "초밥", "라멘", "규동", "메밀소바"],
    "중식": ["짜장면", "짬뽕", "탕수육", "마파두부", "볶음밥"],
    "양식": ["파스타", "스테이크", "피자", "햄버거", "리조또"]
}

st.set_page_config(page_title="오늘의 저녁 추천", page_icon="🍴")

st.title("🍴 오늘 뭐 먹을까?")
st.subheader("결정 장애 해결사, 저녁 메뉴 추천기")

# 사이드바 설정
category = st.sidebar.selectbox("선호하는 종류를 골라주세요", ["모두"] + list(menu_data.keys()))

if st.button("메뉴 추천받기!"):
    if category == "모두":
        all_menus = sum(menu_data.values(), [])
        selection = random.choice(all_menus)
    else:
        selection = random.choice(menu_data[category])
    
    st.balloons() # 축하 효과
    st.success(f"오늘 저녁은 **{selection}** 어떠신가요?")
    
    # 구글 검색 링크 연결
    search_url = f"https://www.google.com/search?q={selection}+맛집"
    st.markdown(f"[📍 주변 맛집 찾기]({search_url})")