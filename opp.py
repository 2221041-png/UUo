import streamlit as st
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lex_rank import LexRankSummarizer
import nltk

# 한글 처리를 위한 토큰 데이터 다운로드 (최초 1회)
@st.cache_resource
def download_nltk():
    nltk.download('punkt')
    nltk.download('punkt_tab')

download_nltk()

st.set_page_config(page_title="노키(No-Key) 요약기", page_icon="⚡")
st.title("⚡ 키 없이 바로 쓰는 긴 글 요약기")
st.info("API 키가 필요 없습니다. 글만 붙여넣고 바로 요약하세요.")

# 입력창
user_text = st.text_area("요약할 내용을 입력하세요:", height=300)

# 몇 줄로 요약할지 선택
num_sentences = st.slider("요약 문장 개수 선택", 1, 10, 3)

if st.button("즉시 요약"):
    if user_text.strip():
        with st.spinner("알고리즘 분석 중..."):
            try:
                # 1. 텍스트 파싱 (한국어 설정)
                parser = PlaintextParser.from_string(user_text, Tokenizer("python"))
                
                # 2. 요약 알고리즘 설정 (LexRank)
                summarizer = LexRankSummarizer()
                
                # 3. 요약 실행
                summary = summarizer(parser.document, num_sentences)
                
                st.subheader("📌 요약 결과")
                for sentence in summary:
                    st.write(f"• {sentence}")
                
                st.success("분석 완료!")
            except Exception as e:
                st.error(f"요약 중 오류가 발생했습니다: {e}")
    else:
        st.warning("요약할 내용을 입력해주세요.")