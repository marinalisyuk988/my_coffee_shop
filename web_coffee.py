import random
import streamlit as st

st.set_page_config(page_title="Симулятор Кофейни PRO", page_icon="☕", layout="centered")

# --- АНИМИРОВАННЫЙ ФОН И СТИЛЬ КОФЕЙНИ ---
st.markdown(
    """
    <style>
    /* Плавный переливающийся кофейный фон */
    .stApp {
        background: linear-gradient(-45deg, #2c1e16, #4a3222, #6f4e37, #3e2723);
        background-size: 400% 400%;
        animation: coffeeGradient 15s ease infinite;
    }

    @keyframes coffeeGradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Полупрозрачная уютная карточка для игрового поля, чтобы текст легко читался */
    .block-container {
        background-color: rgba(255, 250, 244, 0.94);
        border-radius: 20px;
        padding: 2rem 2.5rem !important;
        margin-top: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
    }

    /* Делаем заголовки и текст контрастными кофейными */
    h1, h2, h3, p, label, .stMarkdown {
        color: #2c1e16 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- ИНИЦИАЛИЗАЦИЯ ИГРЫ ---
if "day" not in st.session_state:
    st.session_state.day = 1
    st.session_state.money = 1500
    st.session_state.reputation = 50
    
    # Склад
    st.session_state.beans = 15
    st.session_state.milk = 15
    st.session_state.syrup = 5
    st.session_state.cups = 25
    st.session_state.croissants = 5
    
    # Цены в меню
    st.session_state.price_espresso = 110
    st.session_state.price_cappuccino = 160
    st.session_state.price_raf = 220
    st.session_state.price_croissant = 140
    
    # Улучшения
    st.session_state.has_machine = False
    st.session_state.has_interior = False
    st.session_state.ad_active = False
    
    # Погода, статистика и достижения
    st.session_state.weather = random.choice(["☀️ Солнечно", "☁️ Облачно", "🌧️ Дождь"])
    st.session_state.logs = []
    st.session_state.money_history = [1500]
    st.session_state.perfect_streak = 0
    st.session_state.achievements = []

# Дни недели
DAYS_OF_WEEK = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота 🔥", "Воскресенье 🔥"]
current_weekday = DAYS_OF_WEEK[(st.session_state.day - 1) % 7]
is_weekend = (st.session_state.day - 1) % 7 in [5, 6]

# Шапка с картинкой кофе
st.image(
    "https://unsplash.com",
    use_container_width=True
)
st.title("☕ Симулятор Кофейни PRO")

# Правила
with st.expander("📖 Правила и рецепты (нажми, чтобы открыть)"):
    st.markdown("""
    * **🎯 Цель:** Набрать **100 репутации**. Если уйдешь в минус по деньгам — банкротство!
    * **🧾 Рецепты:**
      * **Эспрессо:** 1 зерна + 1 стакан
      * **Капучино:** 1 зерна + 1 молоко + 1 стакан
      * **Лавандовый раф:** 1 зерна + 1 молоко + 1 сироп + 1 стакан (повышает репутацию!)
      * **Круассан:** готовая выпечка (непроданные вечером списываются!)
    * **🌤️ Погода и выходные:** В субботу и воскресенье гостей в 1.5 раза больше. В дождь берут меньше, но любят уют.
    * **🏠 Аренда:** Каждый вечер списывается **250 ₽**.
    """)

# Проверка конца игры
if st.session_state.money < 0:
    st.error("💀 БАНКРОТСТВО! Деньги закончились. Попробуйте лучше планировать закупки.")
    if st.button("🔄 Начать новую игру", type="primary"):
        st.session_state.clear()
        st.rerun()
    st.stop()

if st.session_state.reputation >= 100:
    st.balloons()
    st.success(f"🏆 ПОБЕДА! Вы построили лучшую кофейню в городе за {st.session_state.day} дней!")
    if st.button("🔄 Сыграть еще раз", type="primary"):
        st.session_state.clear()
        st.rerun()
    st.stop()

# Верхняя панель
st.subheader(f"📅 День {st.session_state.day} ({current_weekday}) | {st.session_state.weather}")

col1, col2, col3 = st.columns(3)
col1.metric("💰 Баланс", f"{st.session_state.money} ₽")
col2.metric("⭐ Репутация", f"{st.session_state.reputation} / 100")
col3.metric("🏆 Достижения", f"{len(st.session_state.achievements)} / 4")

st.progress(st.session_state.reputation / 100)

# Склад
st.info(
    f"📦 **Склад:** 🫘 Зерна: **{st.session_state.beans}** | 🥛 Молоко: **{st.session_state.milk}** | "
    f"🍯 Сироп: **{st.session_state.syrup}** | 🥤 Стаканы: **{st.session_state.cups}** | 🥐 Круассаны: **{st.session_state.croissants}**"
)

# Вкладки управления
tab1, tab2, tab3, tab4 = st.tabs(["🛒 Склад", "📋 Меню и цены", "🛠️ Улучшения", "🏆 Достижения"])

with tab1:
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🫘 Зерна (+10) — 250 ₽", use_container_width=True):
            if st.session_state.money >= 250:
                st.session_state.money -= 250
                st.session_state.beans += 10
                st.rerun()
            else:
                st.toast("Не хватает денег!", icon="❌")

        if st.button("🥛 Молоко (+10) — 180 ₽", use_container_width=True):
            if st.session_state.money >= 180:
                st.session_state.money -= 180
                st.session_state.milk += 10
                st.rerun()
            else:
                st.toast("Не хватает денег!", icon="❌")

        if st.button("🍯 Сироп (+5) — 200 ₽", use_container_width=True):
            if st.session_state.money >= 200:
                st.session_state.money -= 200
                st.session_state.syrup += 5
                st.rerun()
            else:
                st.toast("Не хватает денег!", icon="❌")

    with c2:
        if st.button("🥤 Стаканы (+20) — 150 ₽", use_container_width=True):
            if st.session_state.money >= 150:
                st.session_state.money -= 150
                st.session_state.cups += 20
                st.rerun()
            else:
                st.toast("Не хватает денег!", icon="❌")

        if st.button("🥐 Круассаны (+5) — 300 ₽", use_container_width=True):
            if st.session_state.money >= 300:
                st.session_state.money -= 300
                st.session_state.croissants += 5
                st.rerun()
            else:
                st.toast("Не хватает денег!", icon="❌")
        st.caption("⚠️ Непроданные круассаны портятся в конце дня!")

with tab2:
    m1, m2 = st.columns(2)
    with m1:
        st.session_state.price_espresso = st.slider("☕ Эспрессо (норма ~110 ₽)", 60, 250, st.session_state.price_espresso, 10)
        st.session_state.price_cappuccino = st.slider("🥛 Капучино (норма ~160 ₽)", 100, 350, st.session_state.price_cappuccino, 10)
    with m2:
        st.session_state.price_raf = st.slider("🌸 Лавандовый раф (норма ~220 ₽)", 150, 450, st.session_state.price_raf, 10)
        st.session_state.price_croissant = st.slider("🥐 Круассан (норма ~140 ₽)", 80, 300, st.session_state.price_croissant, 10)

with tab3:
    if not st.session_state.has_machine:
        if st.button("⚡ Профессиональная кофемашина (1200 ₽) — больше гостей в час пик", use_container_width=True):
            if st.session_state.money >= 1200:
                st.session_state.money -= 1200
                st.session_state.has_machine = True
                st.toast("Кофемашина куплена!", icon="🎉")
                st.rerun()
            else:
                st.toast("Недостаточно средств!", icon="❌")
    else:
        st.success("✅ Профессиональная кофемашина установлена (+4 гостя в день)")

    if not st.session_state.has_interior:
        if st.button("🪴 Уютный интерьер и Wi-Fi (1000 ₽) — +2 репутации каждый день", use_container_width=True):
            if st.session_state.money >= 1000:
                st.session_state.money -= 1000
                st.session_state.has_interior = True
                st.toast("Интерьер обновлен!", icon="🎉")
                st.rerun()
            else:
                st.toast("Недостаточно средств!", icon="❌")
    else:
        st.success("✅ Уютный интерьер и Wi-Fi (+2 к репутации ежедневно)")

    if not st.session_state.ad_active:
        if st.button("📢 Запустить рекламу в соцсетях (400 ₽) — приток гостей на 1 день", use_container_width=True):
            if st.session_state.money >= 400:
                st.session_state.money -= 400
                st.session_state.ad_active = True
                st.toast("Реклама запущена на сегодняшнюю смену!", icon="📣")
                st.rerun()
            else:
                st.toast("Недостаточно средств!", icon="❌")
    else:
        st.info("📣 Реклама активна на сегодняшнюю смену!")

with tab4:
    all_ach = [
        ("💰 Кофейный капиталист", "Накопить 5 000 ₽ на счету"),
        ("⭐ Идеальный сервис", "Отработать 3 дня подряд без недовольных гостей"),
        ("🛠️ Техно-магнат", "Купить кофемашину и обновить интерьер"),
        ("👑 Легенда города", "Достичь 90 очков репутации")
    ]
    for title, desc in all_ach:
        if title in st.session_state.achievements:
            st.success(f"**{title}** — {desc} (Получено!)")
        else:
            st.write(f"🔒 **{title}** — {desc}")

st.divider()

# --- ЗАПУСК РАБОЧЕГО ДНЯ ---
if st.button("🚀 ОТКРЫТЬ КОФЕЙНЮ (Начать смену)", type="primary", use_container_width=True):
    day_log = [f"### 📋 Итоги дня {st.session_state.day} ({current_weekday})"]

    if random.randint(1, 100) <= 25:
        events = [
            ("🌟 Местный блогер снял обзор на ваш раф! (+8 репутации)", 8, 0),
            ("🚰 Утром отключили воду на час. (-6 репутации)", -6, 0),
            ("💵 Найдены чаевые в банке за стойкой! (+250 ₽)", 0, 250),
            ("🔧 Замена фильтра в кофемашине. (-300 ₽)", 0, -300),
            ("🏢 Сотрудники соседнего офиса сделали крупный заказ! (+400 ₽)", 2, 400),
        ]
        ev_text, rep_c, mon_c = random.choice(events)
        st.session_state.reputation = max(0, min(100, st.session_state.reputation + rep_c))
        st.session_state.money += mon_c
        day_log.append(f"**⚡ Событие:** {ev_text}")

    customers = random.randint(6, 12) + int(st.session_state.reputation / 10)
