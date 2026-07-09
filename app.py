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
