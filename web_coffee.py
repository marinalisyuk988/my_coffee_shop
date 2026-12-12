
import random
import streamlit as st

st.set_page_config(page_title="Симулятор Кофейни", page_icon="☕", layout="centered")

# Инициализация всех переменных игры
if "day" not in st.session_state:
    st.session_state.day = 1
    st.session_state.money = 1000
    st.session_state.reputation = 50
    st.session_state.beans = 10
    st.session_state.milk = 10
    st.session_state.cups = 15
    st.session_state.price = 150
    st.session_state.logs = []
    st.session_state.money_history = [1000]  # История денег для графика

# Красивая картинка-баннер сверху
st.image(
    "https://unsplash.com",
    use_container_width=True
)

st.title("☕ Симулятор Кофейни")

# Выдвижная панель с правилами
with st.expander("📖 Правила игры (нажми, чтобы прочитать)"):
    st.markdown("""
    * **🎯 Цель игры:** Развить свою кофейню и набрать **100 очков репутации**. Если баланс уйдет в минус — ты обанкротишься!
    * **📦 Склад и рецепты:** На каждую чашку кофе тратится **1 порция зерен, 1 порция молока и 1 стаканчик**. Следи за запасами перед началом дня!
    * **💰 Цены и клиенты:** Чем выше твоя репутация, тем больше людей приходит. Но если задрать цену выше 150 ₽, часть клиентов испугается и уйдет.
    * **😡 Нехватка продуктов:** Если клиент пришел, а кофе не из чего сделать — он уйдет злым, и твоя репутация упадет.
    * **🏠 Аренда:** Каждый вечер автоматически списывается **200 ₽** за аренду помещения.
    """)

# Проверка условий победы или поражения
if st.session_state.money < 0:
    st.image("https://unsplash.com", width=300)
    st.error("💀 БАНКРОТСТВО! У вас закончились деньги. Игра окончена.")
    if st.button("🔄 Начать заново", type="primary"):
        st.session_state.clear()
        st.rerun()
    st.stop()

if st.session_state.reputation >= 100:
    st.balloons()  # Праздничные шарики на весь экран!
    st.image("https://unsplash.com", width=350)
    st.success(f"🏆 ПОБЕДА! Ваша кофейня стала лучшей в городе за {st.session_state.day} дней!")
    if st.button("🔄 Сыграть еще раз", type="primary"):
        st.session_state.clear()
        st.rerun()
    st.stop()

# Верхняя панель показателей
st.subheader(f"📅 День {st.session_state.day}")
col1, col2, col3 = st.columns(3)
col1.metric("💰 Баланс", f"{st.session_state.money} ₽")
col2.metric("⭐ Репутация", f"{st.session_state.reputation} / 100")
col3.metric("🏷️ Цена чашки", f"{st.session_state.price} ₽")

# Шкала прогресса до победы
st.progress(st.session_state.reputation / 100, text="Прогресс до статуса лучшей кофейни города")

# Склад
st.info(
    f"📦 **Склад:** 🫘 Зерна: **{st.session_state.beans}** | 🥛 Молоко: **{st.session_state.milk}** | 🥤 Стаканы: **{st.session_state.cups}**"
)

st.divider()

# Блок закупок и цены
left_col, right_col = st.columns(2)

with left_col:
    st.write("**🛒 Закупка продуктов**")
    if st.button("🫘 Зерна (+10) — 300 ₽", use_container_width=True):
        if st.session_state.money >= 300:
            st.session_state.money -= 300
            st.session_state.beans += 10
            st.rerun()
        else:
            st.toast("Недостаточно денег!", icon="❌")

    if st.button("🥛 Молоко (+10) — 200 ₽", use_container_width=True):
        if st.session_state.money >= 200:
            st.session_state.money -= 200
            st.session_state.milk += 10
            st.rerun()
        else:
            st.toast("Недостаточно денег!", icon="❌")

    if st.button("🥤 Стаканы (+15) — 150 ₽", use_container_width=True):
        if st.session_state.money >= 150:
            st.session_state.money -= 150
            st.session_state.cups += 15
            st.rerun()
        else:
            st.toast("Недостаточно денег!", icon="❌")

with right_col:
    st.write("**⚙️ Настройки кофейни**")
    new_price = st.slider(
        "Цена за чашку кофе (₽)", 50, 400, st.session_state.price, step=10
    )
    if new_price != st.session_state.price:
        st.session_state.price = new_price
        st.rerun()
    st.caption("💡 Оптимальная цена — 150 ₽. Дороже — меньше гостей.")

st.divider()

# Кнопка запуска рабочего дня
if st.button("🚀 ОТКРЫТЬ КОФЕЙНЮ (Начать день)", type="primary", use_container_width=True):
    day_log = [f"### 📋 Итоги дня {st.session_state.day}"]

    # Случайное событие (25% шанс)
    if random.randint(1, 100) <= 25:
        events = [
            ("🌟 Фуд-блогер похвалил ваш латте в соцсетях! (+10 репутации)", 10, 0),
            ("🚰 В районе отключали воду на час, часть гостей ушла. (-8 репутации)", -8, 0),
            ("💵 Вы нашли забытую купюру за кассой! (+200 ₽)", 0, 200),
            ("🔧 Сломался капучинатор, срочный ремонт. (-350 ₽)", 0, -350),
            ("🎶 Уличный музыкант собрал толпу у вашего входа! (+5 репутации)", 5, 0),
        ]
        text, rep_c, mon_c = random.choice(events)
        st.session_state.reputation = max(0, min(100, st.session_state.reputation + rep_c))
        st.session_state.money += mon_c
        day_log.append(f"**⚡ Событие дня:** {text}")

    # Расчет клиентов
    base = random.randint(5, 12)
    rep_bonus = int(st.session_state.reputation / 10)
    penalty = max(0, (st.session_state.price - 150) // 20)
    customers = max(1, base + rep_bonus - penalty)

    served = 0
    missed = 0
    for _ in range(customers):
        if st.session_state.beans > 0 and st.session_state.milk > 0 and st.session_state.cups > 0:
            st.session_state.beans -= 1
            st.session_state.milk -= 1
            st.session_state.cups -= 1
            st.session_state.money += st.session_state.price
            served += 1
        else:
            missed += 1

    rent = 200
    st.session_state.money -= rent

    day_log.append(f"👥 **Клиентов пришло:** {customers} | **Обслужено:** {served}")
    day_log.append(f"💰 **Выручка:** +{served * st.session_state.price} ₽ *(Аренда: -{rent} ₽)*")

    if missed > 0:
        st.session_state.reputation = max(0, st.session_state.reputation - missed * 2)
        day_log.append(f"😡 **Ушли без кофе:** {missed} чел. *(Репутация снижена!)*")
    else:
        st.session_state.reputation = min(100, st.session_state.reputation + 2)
        day_log.append("😊 **Все клиенты довольны!** Репутация +2")

    st.session_state.logs = day_log
    st.session_state.money_history.append(st.session_state.money)
    st.session_state.day += 1
    st.rerun()

# Вывод журнала событий
if st.session_state.logs:
    with st.container(border=True):
        for line in st.session_state.logs:
            st.markdown(line)

# График финансов (появляется после первого дня)
if len(st.session_state.money_history) > 1:
    st.subheader("📈 Динамика бюджета")
    st.line_chart(st.session_state.money_history)
