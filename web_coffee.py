
import random
import streamlit as st

st.set_page_config(page_title="Симулятор Кофейни", page_icon="☕")

# Инициализация состояния игры (чтобы прогресс не сбрасывался при нажатии кнопок)
if "day" not in st.session_state:
  st.session_state.day = 1
  st.session_state.money = 1000
  st.session_state.reputation = 50
  st.session_state.beans = 10
  st.session_state.milk = 10
  st.session_state.cups = 15
  st.session_state.price = 150
  st.session_state.logs = []
  st.session_state.game_over = False

st.title("☕ Симулятор Кофейни")

# Проверка условий победы или поражения
if st.session_state.money < 0:
  st.error("💀 БАНКРОТСТВО! У вас закончились деньги. Игра окончена.")
  if st.button("Начать заново"):
    st.session_state.clear()
    st.rerun()
  st.stop()

if st.session_state.reputation >= 100:
  st.success(
      f"🏆 ПОБЕДА! Ваша кофейня стала лучшей в городе за {st.session_state.day}"
      " дней!"
  )
  if st.button("Сыграть еще раз"):
    st.session_state.clear()
    st.rerun()
  st.stop()

# Верхняя панель показателей
st.subheader(f"День {st.session_state.day}")
col1, col2, col3 = st.columns(3)
col1.metric("Баланс", f"{st.session_state.money} ₽")
col2.metric("Репутация", f"{st.session_state.reputation} / 100")
col3.metric("Цена чашки", f"{st.session_state.price} ₽")

# Склад
st.info(
    f"📦 **Склад:** Зерна: {st.session_state.beans} порц. | Молоко:"
    f" {st.session_state.milk} порц. | Стаканы: {st.session_state.cups} шт."
)

st.divider()

# Блок закупок и цены
left_col, right_col = st.columns(2)

with left_col:
  st.write("**🛒 Закупка продуктов**")
  if st.button("Зерна (+10) — 300 ₽", use_container_width=True):
    if st.session_state.money >= 300:
      st.session_state.money -= 300
      st.session_state.beans += 10
      st.rerun()
    else:
      st.toast("Недостаточно денег!", icon="❌")

  if st.button("Молоко (+10) — 200 ₽", use_container_width=True):
    if st.session_state.money >= 200:
      st.session_state.money -= 200
      st.session_state.milk += 10
      st.rerun()
    else:
      st.toast("Недостаточно денег!", icon="❌")

  if st.button("Стаканы (+15) — 150 ₽", use_container_width=True):
    if st.session_state.money >= 150:
      st.session_state.money -= 150
      st.session_state.cups += 15
      st.rerun()
    else:
      st.toast("Недостаточно денег!", icon="❌")

with right_col:
  st.write("**⚙️ Настройки**")
  new_price = st.slider(
      "Цена за чашку кофе (₽)", 50, 400, st.session_state.price, step=10
  )
  if new_price != st.session_state.price:
    st.session_state.price = new_price
    st.rerun()

st.divider()

# Кнопка запуска рабочего дня
if st.button(
    "🚀 НАЧАТЬ РАБОЧИЙ ДЕНЬ", type="primary", use_container_width=True
):
  day_log = [f"--- **Итоги дня {st.session_state.day}** ---"]

  # Случайное событие (20% шанс)
  if random.randint(1, 100) <= 20:
    events = [
        ("Фуд-блогер похвалил ваш кофе! (+10 репутации)", 10, 0),
        ("Отключали воду на час. (-8 репутации)", -8, 0),
        ("Найдена заначка за кассой! (+200 ₽)", 0, 200),
        ("Ремонт кофемашины. (-350 ₽)", 0, -350),
    ]
    text, rep_c, mon_c = random.choice(events)
    st.session_state.reputation = max(
        0, min(100, st.session_state.reputation + rep_c)
    )
    st.session_state.money += mon_c
    day_log.append(f"⚡ *Событие:* {text}")

  # Расчет клиентов
  base = random.randint(5, 12)
  rep_bonus = int(st.session_state.reputation / 10)
  penalty = max(0, (st.session_state.price - 150) // 20)
  customers = max(1, base + rep_bonus - penalty)

  served = 0
  missed = 0
  for _ in range(customers):
    if (
        st.session_state.beans > 0
        and st.session_state.milk > 0
        and st.session_state.cups > 0
    ):
      st.session_state.beans -= 1
      st.session_state.milk -= 1
      st.session_state.cups -= 1
      st.session_state.money += st.session_state.price
      served += 1
    else:
      missed += 1

  rent = 200
  st.session_state.money -= rent

  day_log.append(f"👥 Клиентов пришло: {customers} | Обслужено: {served}")
  day_log.append(
      f"💰 Выручка: +{served * st.session_state.price} ₽ (Аренда: -{rent} ₽)"
  )

  if missed > 0:
    st.session_state.reputation = max(
        0, st.session_state.reputation - missed * 2
    )
    day_log.append(f"😡 Ушли без кофе: {missed} чел. (Репутация снижена)")
  else:
    st.session_state.reputation = min(100, st.session_state.reputation + 2)
    day_log.append("😊 Все довольны! Репутация +2")

  st.session_state.logs = day_log
  st.session_state.day += 1
  st.rerun()

# Вывод журнала событий
if st.session_state.logs:
  for line in st.session_state.logs:
    st.write(line)
