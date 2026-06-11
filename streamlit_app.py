import streamlit as st

# 1. 가상의 도서 데이터 베이스 (기존 파이썬 데이터 구조를 활용하세요)
BOOK_DATABASE = {
    "파이썬 마스터": {"available": True, "location": "A-3 서가 (컴퓨터/IT)"},
    "스트림릿으로 웹앱 만들기": {"available": False, "location": "A-5 서가 (컴퓨터/IT)"},
    "데이터 분석 기초": {"available": True, "location": "B-1 서가 (데이터과학)"},
    "어린 왕자": {"available": True, "location": "C-2 서가 (문학)"},
}

# 2. 스트림릿 앱 레이아웃 설정
st.title("📚 도서 검색 및 위치 안내 시스템")
st.markdown("찾으시는 도서의 이름을 입력하시면 대출 가능 여부와 위치를 알려드립니다.")
st.write("---")

# 3. 사용자 입력 받기
search_term = st.text_input("🔍 도서명을 입력하세요:", placeholder="예: 파이썬 마스터")

# 4. 검색 로직 및 결과 출력
if search_term:
    # 부분 일치 검색이 가능하도록 처리
    found_books = {title: info for title, info in BOOK_DATABASE.items() if search_term.lower() in title.lower()}
    
    if found_books:
        st.subheader(f"'{search_term}' 검색 결과")
        
        for title, info in found_books.items():
            # 대출 가능 여부에 따른 스타일링
            if info["available"]:
                status_badge = "🟢 대출 가능"
                status_color = "green"
            else:
                status_badge = "🔴 대출 중 (대출 불가)"
                status_color = "red"
                
            # 결과 카드 형태로 출력
            with st.container():
                st.markdown(f"### **{title}**")
                st.markdown(f"* **대출 상태:** :{status_color}[{status_badge}]")
                st.markdown(f"* **도서 위치:** `{info['location']}`")
                st.write("---")
    else:
        st.error("❌ 검색하신 도서를 찾을 수 없습니다. 도서명을 다시 확인해주세요.")
else:
    # 검색어가 없을 때 보여줄 기본 안내
    st.info("💡 위의 입력창에 도서명을 입력하고 엔터(Enter)를 누르세요.")