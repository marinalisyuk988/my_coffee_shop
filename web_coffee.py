import random
import streamlit as st

st.set_page_config(page_title="Кофейня PRO", page_icon="☕")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(-45deg, #2c1e16, #4a3222, #6f4e37, #3e2723);
    background-size: 400% 400%;
    animation: bg 15s ease infinite;
}
@keyframes bg {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
.block-container {
    background-color: rgba(255, 250, 244, 0.95);
    border-radius: 20px;
    padding: 2rem !important;
    margin-top: 1.5rem;
}
h1, h2, h3, p, label, .stMarkdown { color: #2c1e16 !important; }
</style>
""", unsafe_allow_html=True)

if "day" not in st.session_state:
    st.session_state.day = 1
    st.session_state.money = 1500
    st.session_state.rep = 50
    st.session_state.beans = 15
    st.session_state.milk = 15
    st.session_state.syrup = 5
    st.session_state.cups = 25
    st.session_state.cro = 5
    st.session_state.p_esp = 110
    st.session_state.p_cap = 160
    st.session_state.p_raf = 220
    st.session_state.p_cro = 140
    st.session_state.mach = False
    st.session_state.inter = False
    st.session_state.ad = False
    st.session_state.weather = "☀️ Солнечно"
    st.session_state.logs = list()
    st.session_state.hist = list((1500,))
    st.session_state.achs = list()

st.image("https://unsplash.com", use_container_width=True)
st.title("☕ Симулятор Кофейни PRO")

with st.expander("📖 Правила и рецепты (нажми, чтобы открыть)"):
    st.markdown("""
    * **🎯 Цель игры:** Развить свою кофейню и набрать **100 очков репутации**. Если баланс уйдет в минус — ты обанкротишься!
    * **🧾 Рецепты напитков и еды:**
      * **Эспрессо:** 1 порция зерен + 1 стакан (оптимальная цена ~110 ₽, потолок — 160 ₽).
      * **Капучино:** 1 порция зерен + 1 порция молока + 1 стакан (оптимальная цена ~160 ₽, потолок — 230 ₽).
      * **Лавандовый раф:** 1 порция зерен + 1 порция молока + 1 сироп + 1 стакан (оптимальная цена ~220 ₽, потолок — 300 ₽). **Каждый проданный раф дает +1 к репутации!**
      * **Круассан:** готовая выпечка (потолок цены — 200 ₽). Гости берут его к кофе с вероятностью 40%. **Внимание:** все непроданные за день круассаны вечером списываются!
    * **😡 Недовольные гости:** Если клиент пришел, но не хватило продуктов или цена оказалась выше потолка — он уйдет злым, и репутация упадет на 2 очка за каждого. Если все довольны — репутация вырастет на +2.
    * **🌤️ Погода и выходные:** В субботу и воскресенье поток гостей вырастает в 1.5 раза — закупай продукты заранее!
    * **🏠 Аренда:** Каждый вечер автоматически списывается **250 ₽** за аренду помещения.
    """)

if st.session_state.money < 0:
    st.error("💀 БАНКРОТСТВО! Деньги закончились.")
    if st.button("🔄 Заново"):
        st.session_state.clear()
        st.rerun()
    st.stop()

if st.session_state.rep >= 100:
    st.balloons()
    st.success(f"🏆 ПОБЕДА за {st.session_state.day} дней!")
    if st.button("🔄 Еще раз"):
        st.session_state.clear()
        st.rerun()
    st.stop()

days = ("Пн", "Вт", "Ср", "Чт", "Пт", "Сб 🔥", "Вс 🔥")
day_idx = (st.session_state.day - 1) % 7
wday = days[day_idx]
st.subheader(f"📅 День {st.session_state.day} ({wday}) | {st.session_state.weather}")

c1, c2, c3 = st.columns(3)
c1.metric("💰 Баланс", f"{st.session_state.money} ₽")
c2.metric("⭐ Репутация", f"{st.session_state.rep}/100")
c3.metric("🏆 Награды", f"{len(st.session_state.achs)}/3")
st.progress(st.session_state.rep / 100)

st.info(f"📦 Зерна: {st.session_state.beans} | Молоко: {st.session_state.milk} | Сироп: {st.session_state.syrup} | Стаканы: {st.session_state.cups} | Круассаны: {st.session_state.cro}")

t1, t2, t3 = st.tabs(("🛒 Склад", "📋 Цены", "🛠️ Улучшения"))

with t1:
    b1, b2 = st.columns(2)
    with b1:
        if st.button("🫘 Зерна +10 (250 ₽)", use_container_width=True) and st.session_state.money >= 250:
            st.session_state.money -= 250; st.session_state.beans += 10; st.rerun()
        if st.button("🥛 Молоко +10 (180 ₽)", use_container_width=True) and st.session_state.money >= 180:
            st.session_state.money -= 180; st.session_state.milk += 10; st.rerun()
        if st.button("🍯 Сироп +5 (200 ₽)", use_container_width=True) and st.session_state.money >= 200:
            st.session_state.money -= 200; st.session_state.syrup += 5; st.rerun()
    with b2:
        if st.button("🥤 Стаканы +20 (150 ₽)", use_container_width=True) and st.session_state.money >= 150:
            st.session_state.money -= 150; st.session_state.cups += 20; st.rerun()
        if st.button("🥐 Круассаны +5 (300 ₽)", use_container_width=True) and st.session_state.money >= 300:
            st.session_state.money -= 300; st.session_state.cro += 5; st.rerun()

with t2:
    st.session_state.p_esp = st.slider("☕ Эспрессо (норма ~110 ₽)", 60, 250, st.session_state.p_esp, 10)
    st.session_state.p_cap = st.slider("🥛 Капучино (норма ~160 ₽)", 100, 350, st.session_state.p_cap, 10)
    st.session_state.p_raf = st.slider("🌸 Раф (норма ~220 ₽)", 150, 450, st.session_state.p_raf, 10)
    st.session_state.p_cro = st.slider("🥐 Круассан (норма ~140 ₽)", 80, 300, st.session_state.p_cro, 10)

with t3:
    if not st.session_state.mach and st.button("⚡ Кофемашина (1200 ₽) — +4 гостя/день", use_container_width=True) and st.session_state.money >= 1200:
        st.session_state.money -= 1200; st.session_state.mach = True; st.rerun()
    elif st.session_state.mach:
        st.success("✅ Кофемашина куплена")
    if not st.session_state.inter and st.button("🪴 Интерьер (1000 ₽) — +2 реп./день", use_container_width=True) and st.session_state.money >= 1000:
        st.session_state.money -= 1000; st.session_state.inter = True; st.rerun()
    elif st.session_state.inter:
        st.success("✅ Интерьер обновлен")
    if not st.session_state.ad and st.button("📢 Реклама (400 ₽) — +6 гостей на смену", use_container_width=True) and st.session_state.money >= 400:
        st.session_state.money -= 400; st.session_state.ad = True; st.rerun()
    elif st.session_state.ad:
        st.info("📣 Реклама активна")

if st.button("🚀 ОТКРЫТЬ КОФЕЙНЮ (Начать смену)", type="primary", use_container_width=True):
    s = st.session_state
    log = list((f"**📋 Итоги дня {s.day}:**",))
    cust = random.randint(6, 12) + s.rep // 10 + (4 if s.mach else 0) + (6 if s.ad else 0)
    if day_idx >= 5:
        cust = int(cust * 1.5)
    s.ad = False
    rev, ok_cnt, bad_cnt = 0, 0, 0
    for _ in range(cust):
        d = random.choice(("esp", "cap", "raf"))
        if d == "esp" and s.p_esp <= 160 and s.beans > 0 and s.cups > 0:
            s.beans -= 1; s.cups -= 1; rev += s.p_esp; ok_cnt += 1
        elif d == "cap" and s.p_cap <= 230 and s.beans > 0 and s.milk > 0 and s.cups > 0:
            s.beans -= 1; s.milk -= 1; s.cups -= 1; rev += s.p_cap; ok_cnt += 1
        elif d == "raf" and s.p_raf <= 300 and s.beans > 0 and s.milk > 0 and s.syrup > 0 and s.cups > 0:
            s.beans -= 1; s.milk -= 1; s.syrup -= 1; s.cups -= 1; rev += s.p_raf; ok_cnt += 1
            s.rep = min(100, s.rep + 1)
        else:
            bad_cnt += 1
            continue
        if random.random() < 0.4 and s.cro > 0 and s.p_cro <= 200:
            s.cro -= 1; rev += s.p_cro
    s.cro = 0
    s.money += rev - 250
    s.rep = max(0, min(100, s.rep - bad_cnt * 2 + (2 if bad_cnt == 0 else 0) + (2 if s.inter else 0)))
    if s.money >= 5000 and "💰 Капиталист" not in s.achs:
        s.achs.append("💰 Капиталист"); log.append("🏆 Награда: Капиталист!")
    if s.mach and s.inter and "🛠️ Магнат" not in s.achs:
        s.achs.append("🛠️ Магнат"); log.append("🏆 Награда: Магнат!")
    if s.rep >= 90 and "👑 Легенда" not in s.achs:
        s.achs.append("👑 Легенда"); log.append("🏆 Награда: Легенда!")
    log.append(f"👥 Гостей: {cust} | Обслужено: {ok_cnt} | Ушли: {bad_cnt}")
    log.append(f"💰 Выручка: +{rev} ₽ (Аренда: -250 ₽)")
    s.logs = log
    s.hist.append(s.money)
    s.day += 1
    s.weather = random.choice(("☀️ Солнечно", "☁️ Облачно", "🌧️ Дождь"))
    st.rerun()

for line in st.session_state.logs:
    st.write(line)
if len(st.session_state.hist) > 1:
    st.line_chart(st.session_state.hist)
