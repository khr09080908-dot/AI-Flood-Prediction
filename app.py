import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="AI 스마트 도시 홍수 위험 예측 시스템",
    page_icon="🌧️",
    layout="wide"
)

st.title("🌧️ AI 활용 스마트 도시 홍수 위험 예측 시스템")
st.write("도시 환경 데이터를 기반으로 홍수 위험도를 분석하고 대응 방안을 제시하는 시스템입니다.")

st.sidebar.header("환경 데이터 입력")

rainfall = st.sidebar.slider(
    "강수량(mm)",
    0,
    500,
    100
)

temperature = st.sidebar.slider(
    "기온(℃)",
    -10,
    40,
    20
)

river_level = st.sidebar.slider(
    "하천 수위(m)",
    0.0,
    10.0,
    3.0
)

drainage = st.sidebar.slider(
    "배수 시설 효율(%)",
    0,
    100,
    70
)
risk_score = 0

if rainfall > 200:
    risk_score += 40
elif rainfall > 100:
    risk_score += 20

if river_level > 7:
    risk_score += 40
elif river_level > 4:
    risk_score += 20

if drainage < 50:
    risk_score += 20
elif drainage < 70:
    risk_score += 10


if risk_score >= 70:
    risk = "위험 🔴"
elif risk_score >= 40:
    risk = "주의 🟡"
else:
    risk = "안전 🟢"
st.subheader("📊 홍수 위험 분석 결과")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "위험 점수",
        f"{risk_score}점"
    )

with col2:
    st.metric(
        "현재 위험 단계",
        risk
    )


data = pd.DataFrame({
    "항목": ["강수량", "기온", "하천 수위", "배수 효율"],
    "값": [rainfall, temperature, river_level, drainage]
})

st.bar_chart(
    data.set_index("항목")
)
st.subheader("🏙️ AI 기반 도시 대응 방안")

if risk_score >= 70:
    st.error(
        "긴급 대응 필요: 배수 시설 점검, 저지대 주민 대피 안내, 실시간 모니터링 강화"
    )

elif risk_score >= 40:
    st.warning(
        "주의 단계: 하천 수위 확인 및 배수 시설 관리가 필요합니다."
    )

else:
    st.success(
        "현재 홍수 위험은 낮은 상태입니다. 지속적인 데이터 관찰이 필요합니다."
    )


st.info(
    "이 시스템은 강수량, 하천 수위, 배수 효율 등의 데이터를 활용하여 "
    "스마트 도시 환경에서 홍수 위험을 예측하는 모의 프로그램입니다."
)
