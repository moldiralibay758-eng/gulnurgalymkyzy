
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Smart Travel",
    page_icon="✈️",
    layout="wide"
)

# Қара дизайн
st.markdown("""
<style>
.stApp {
    background-color: #121212;
}

h1, h2, h3, p, label, span {
    color: white !important;
}

div[data-testid="stMetric"] {
    background-color: #252525;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #444444;
}

.stButton > button {
    background-color: #2878B8;
    color: white;
    border-radius: 10px;
    border: none;
    height: 45px;
}

.stButton > button:hover {
    background-color: #145A8D;
    color: white;
}

.stTextInput input,
.stNumberInput input {
    background-color: #292929;
    color: white;
}

div[data-testid="stExpander"] {
    background-color: #252525;
}

</style>
""", unsafe_allow_html=True)

# Басты бет
st.title("✈️ SMART TRAVEL")

st.markdown(
    "<h3 style='text-align:center;'>Саяхатты жоспарлау жүйесі</h3>",
    unsafe_allow_html=True
)

st.write("Саяхат шығындарын есептеп, өз бюджетіңізді бақылаңыз.")

st.divider()

# Пайдаланушы
st.header("👤 Саяхатшы туралы")

name = st.text_input("Атыңыз")

city = st.selectbox(
    "Саяхат бағыты",
    ["Стамбул", "Париж", "Дубай", "Токио", "Анталия", "Лондон"]
)

# Саяхат туралы
st.header("📅 Саяхат мәліметтері")

col1, col2 = st.columns(2)

with col1:
    days = st.number_input(
        "Саяхат күндері",
        min_value=1,
        value=5
    )

with col2:
    people = st.number_input(
        "Адам саны",
        min_value=1,
        value=2
    )

# Шығындар
st.header("💳 Саяхат шығындары")

col1, col2 = st.columns(2)

with col1:
    transport = st.number_input(
        "✈️ Жол ақысы (₸)",
        min_value=0,
        value=120000
    )

    hotel = st.number_input(
        "🏨 Қонақүй (₸)",
        min_value=0,
        value=80000
    )

    food = st.number_input(
        "🍽️ Тамақтану (₸)",
        min_value=0,
        value=40000
    )

with col2:
    entertainment = st.number_input(
        "🎡 Демалыс (₸)",
        min_value=0,
        value=30000
    )

    shopping = st.number_input(
        "🛍️ Сауда (₸)",
        min_value=0,
        value=20000
    )

    other = st.number_input(
        "📦 Басқа шығындар (₸)",
        min_value=0,
        value=10000
    )

st.divider()

# Есептеу
if st.button("🌍 САЯХАТТЫ ЕСЕПТЕУ", use_container_width=True):

    if not name.strip():
        st.warning("Атыңызды енгізіңіз!")

    else:
        expenses = {
            "Жол ақысы": transport,
            "Қонақүй": hotel,
            "Тамақтану": food,
            "Демалыс": entertainment,
            "Сауда": shopping,
            "Басқа шығындар": other
        }

        total = sum(expenses.values())
        daily = total / days
        person = total / people

        st.divider()

        st.header(f"📋 {name}, сіздің нәтижеңіз")

        st.success(f"Саяхат бағыты: {city}")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "💰 Жалпы шығын",
            f"{total:,.0f} ₸"
        )

        c2.metric(
            "📅 Бір күнге",
            f"{daily:,.0f} ₸"
        )


        c3.metric(
            "👥 Бір адамға",
            f"{person:,.0f} ₸"
        )

        # Диаграмма
        st.header("📊 Шығындар диаграммасы")

        df = pd.DataFrame({
            "Санат": list(expenses.keys()),
            "Сома": list(expenses.values())
        })

        df = df[df["Сома"] > 0]

        if not df.empty:
            st.bar_chart(
                df,
                x="Санат",
                y="Сома",
                color="#2878B8"
            )

        # Қорытынды
        st.header("📈 Қаржылық қорытынды")

        if daily <= 20000:
            st.success("Үнемді саяхат! Бюджетіңіз жақсы жоспарланған.")
        elif daily <= 50000:
            st.info("Орташа бюджет. Саяхатыңыз сәтті өтсін!")
        else:
            st.warning("Саяхат шығындарыңыз жоғары.")

        # Прогресс
        st.header("🎯 Саяхат жоспары")

        st.progress(min(days / 30, 1.0))

        st.write(f"Саяхат ұзақтығы: {days} күн")

        # Толық ақпарат
        with st.expander("📂 Барлық шығындарды көру"):
            for category, amount in expenses.items():
                st.write(f"{category}: {amount:,.0f} ₸")

        st.caption("SMART TRAVEL © 2026")

