import streamlit as st

# 🎈 앱 제목
st.title("💫 MBTI로 알아보는 나의 진로 추천!")

# 👋 간단한 소개
st.write("""
안녕! 👋  
너의 MBTI를 선택하면, 그 성격에 어울리는 진로 2가지를 추천해줄게 💡  
(그냥 재미로 보면서 자기 이해도 해보자구 😄)
""")

# 🎯 MBTI 리스트
mbti_list = [
    "INTJ", "INTP", "ENTJ", "ENTP",
    "INFJ", "INFP", "ENFJ", "ENFP",
    "ISTJ", "ISFJ", "ESTJ", "ESFJ",
    "ISTP", "ISFP", "ESTP", "ESFP"
]

# 🌟 MBTI 선택
selected_mbti = st.selectbox("👉 너의 MBTI를 골라봐!", mbti_list)

# 🎓 MBTI별 진로 추천 데이터
career_dict = {
    "INTJ": ["데이터 과학자 📊", "전략 컨설턴트 🧠"],
    "INTP": ["연구원 🔬", "개발자 💻"],
    "ENTJ": ["경영 컨설턴트 💼", "프로젝트 매니저 📋"],
    "ENTP": ["창업가 🚀", "마케팅 기획자 📣"],
    "INFJ": ["심리상담가 💬", "사회복지사 🤝"],
    "INFP": ["작가 ✍️", "예술가 🎨"],
    "ENFJ": ["교사 👩‍🏫", "HR 매니저 🧩"],
    "ENFP": ["크리에이터 🎥", "홍보 전문가 📢"],
    "ISTJ": ["회계사 🧾", "행정직 공무원 🏛️"],
    "ISFJ": ["간호사 🏥", "교직원 🧑‍🏫"],
    "ESTJ": ["팀장/관리자 📋", "재무 분석가 💹"],
    "ESFJ": ["상담 교사 🗣️", "서비스 매니저 💁‍♀️"],
    "ISTP": ["엔지니어 🔧", "파일럿 ✈️"],
    "ISFP": ["디자이너 🎨", "사진작가 📷"],
    "ESTP": ["영업 전문가 💼", "이벤트 플래너 🎉"],
    "ESFP": ["배우 🎭", "방송인 🎤"]
}

# 💡 선택한 MBTI에 따른 추천 출력
if selected_mbti:
    st.subheader(f"✨ {selected_mbti} 타입에게 어울리는 진로는?")
    careers = career_dict.get(selected_mbti, ["(데이터 없음 😅)", "(데이터 없음 😅)"])
    st.write(f"1️⃣ {careers[0]}")
    st.write(f"2️⃣ {careers[1]}")
    st.success("이 중에 마음이 끌리는 게 있다면, 관련 경험을 조금씩 쌓아보는 것도 좋아요! 🌱")

# 🎉 푸터
st.markdown("---")
st.caption("Made with ❤️ for curious teens by Streamlit")
