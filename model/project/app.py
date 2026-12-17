import streamlit as st

from model import destination, luggage, shopping
from model import get_packing_list, predict_luggage

# 網站基本設定

st.set_page_config(
    page_title="智慧行李重量預測系統",
    page_icon="🧳",
    layout="wide"
)

# 網站標題

st.title("🧳 智慧行李重量預測系統")

st.subheader("Smart Luggage Weight Prediction System")

st.write(
    "透過統計分析與蒙地卡羅模擬，"
    "預測出國及回國行李重量，"
    "協助旅客降低行李超重風險。"
)

st.divider()

# 旅遊條件設定

st.sidebar.header("旅遊條件設定")

country = st.sidebar.selectbox(
    "旅遊國家",
    destination["Country"].unique()
)

season = st.sidebar.selectbox(
    "旅遊季節",
    destination["Season"].unique()
)

days = st.sidebar.number_input(
    "旅遊天數",
    min_value=1,
    max_value=30,
    value=7,
    step=1
)

size = st.sidebar.selectbox(
    "行李箱尺寸（吋）",
    sorted(luggage["Size_inch"].unique())
)

shopping_level = st.sidebar.selectbox(
    "購物程度",
    shopping["Shopping_Level"].unique()
)

weight_limit = st.sidebar.number_input(
    "航空公司行李重量限制（kg）",
    min_value=1.0,
    max_value=50.0,
    value=23.0,
    step=0.5
)

# 取得目的地氣候及建議清單

climate, packing_list = get_packing_list(
    country, season, days
)

st.header("旅遊資訊")

col1, col2, col3 = st.columns(3)

col1.metric("旅遊國家", country)
col2.metric("目的地氣候", climate)
col3.metric("旅遊天數", f"{days} 天")

st.divider()

st.header("建議行李清單")

st.dataframe(
    packing_list[["Item", "Quantity", "Mean_g"]],
    hide_index=True,
    width="stretch"
)

# 執行行李重量預測

prediction = predict_luggage(
    country=country,
    season=season,
    days=days,
    size=size,
    shopping_level=shopping_level,
    weight_limit=weight_limit
)

st.divider()

st.header("行李重量預測結果")

col1, col2 = st.columns(2)

col1.metric(
    "出國預測重量",
    f'{prediction["departure_mean"]:.2f} kg'
)

col2.metric(
    "回國預測重量",
    f'{prediction["return_mean"]:.2f} kg'
)

col3, col4 = st.columns(2)

col3.metric(
    "出國超重機率",
    f'{prediction["departure_risk"]:.2%}'
)

col4.metric(
    "回國超重機率",
    f'{prediction["return_risk"]:.2%}'
)
