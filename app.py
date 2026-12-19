import streamlit as st
import time

# --- Мнимая база данных для примера ---
UNIVERSITIES = {
    "Сеченовский университет": {"город": "Москва", "бюджетные_места": 1200},
    "РНИМУ им. Пирогова": {"город": "Москва", "бюджетные_места": 950},
    "Первый СПбГМУ им. Павлова": {"город": "Санкт-Петербург", "бюджетные_места": 800},
}

COSTS = {
    "Москва": {"проживание": 30000, "питание": 15000},
    "Санкт-Петербург": {"проживание": 25000, "питание": 14000},
}

# --- Логика функций ---
def calculate_chances(ball_ege, university_name):
    uni = UNIVERSITIES.get(university_name, {})
    budget = uni.get("бюджетные_места", 0)
    # Упрощенная формула шансов поступления
    chance = min(100, max(0, int((ball_ege / 300) * 100 + (budget / 1000))))
    return f"Высокий шанс поступления ({chance}%)" if chance > 70 else f"Низкий шанс ({chance}%). Рассмотрите другие варианты."

def calculate_budget(city, extra=5000):
    base = COSTS.get(city, {"проживание": 20000, "питание": 10000})
    total = base["проживание"] + base["питание"] + extra
    return total

def pomodoro_timer(minutes):
    progress_bar = st.progress(0)
    status_text = st.empty()
    for i in range(minutes):
        status_text.text(f"⏱ Работа: {i+1}/{minutes} мин")
        time.sleep(60) 
        progress_bar.progress((i + 1) / minutes)
    st.success("✅ Время вышло! Пора отдохнуть.")

# --- Интерфейс Streamlit ---
st.set_page_config(page_title="Медикул", page_icon="🩺", layout="wide")
st.title("🩺 Медикул — Умный помощник студента-медика")

tab1, tab2, tab3, tab4 = st.tabs(["Поступление", "Финансы", "Обучение", "Таймер"])

with tab1:
    st.header("🎓 Подготовка к поступлению")
    uni = st.selectbox("Выберите вуз", list(UNIVERSITIES.keys()))
    ball = st.number_input("Сумма баллов ЕГЭ", min_value=100, max_value=300, value=240)
    if st.button("Оценить шансы"):
        st.info(calculate_chances(ball, uni))

with tab2:
    st.header("💰 Расчет бюджета")
    city = st.selectbox("Город обучения", ["Москва", "Санкт-Петербург"])
    extra = st.number_input("Карманные расходы в месяц (₽)", min_value=0, value=5000)
    if st.button("Рассчитать бюджет"):
        total = calculate_budget(city, extra)
        st.success(f"Ориентировочные затраты в месяц: **{total:,} ₽**")

with tab3:
    st.header("🧠 Оптимизация обучения и ИИ-помощник")
    st.markdown("Здесь может быть интеграция с API распознавания речи и генерации тестов.")
    with st.expander("Пример карточки для запоминания"):
        st.write("**Тема:** Анатомия сердца")
        st.write("- 4 камеры: 2 предсердия, 2 желудочка")
        st.write("- Клапаны предотвращают обратный ток крови")
        st.write("Тест: Сколько камер в сердце человека? [ ] 2 [x] 4")

with tab4:
    st.header("⏱ Таймер Помодоро")
    mins = st.slider("Время работы (минуты)", 5, 60, 25)
    if st.button("Начать работу"):
        pomodoro_timer(mins)
