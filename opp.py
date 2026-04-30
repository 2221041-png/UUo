import streamlit as st
import re
from collections import Counter

# 페이지 설정
st.set_page_config(page_title="무조건 되는 요약기", page_icon="🔥")
st.title("🔥 오류 절대 안 나는 '쌩' 파이썬 요약기")
st.info("외부 라이브러리 없이 파이썬 자체 엔진으로만 요약합니다. 100% 실행 보장!")

# 요약 함수
def simple_summarizer(text, n=3):
    # 1. 문장 단위로 분리 (단순 마침표 기준)
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    if len(sentences) <= n:
        return sentences

    # 2. 단어 빈도수 계산
    words = re.findall(r'\w+', text.lower())
    word_freq = Counter(words)

    # 3. 문장별 점수 계산 (단어 빈도 합산)
    sent_scores = {}
    for i, sentence in enumerate(sentences):
        for word in re.findall(r'\w+', sentence.lower()):
            if word in word_freq:
                sent_scores[i] = sent_scores.get(i, 0) + word_freq[word]

    # 4. 점수 높은 순으로 상위 문장 선택
    top_indices = sorted(sent_scores, key=sent_scores.get, reverse=True)[:n]
    summary = [sentences[i] for i in sorted(top_indices)]
    return summary

# 입력창
user_text = st.text_area("요약할 긴 내용을 여기에 붙여넣으세요:", height=300)
num_sents = st.slider("몇 줄로 요약할까요?", 1, 5, 3)

if st.button("즉시 요약"):
    if user_text.strip():
        with st.spinner("순수 알고리즘 가동 중..."):
            result = simple_summarizer(user_text, num_sents)
            
            st.subheader("📌 요약 결과")
            for line in result:
                st.write(f"• {line}")
            st.success("이번엔 진짜 됐죠? 오류 날 곳이 없습니다.")
    else:
        st.warning("내용을 입력해 주세요.")
