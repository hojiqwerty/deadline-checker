from datetime import date, datetime, time, timedelta, timezone
import html
import streamlit as st

st.set_page_config(
    page_title="Проверка студенческих дедлайнов",
    page_icon="📅",
    layout="centered",
)

# Крупный шрифт и аккуратные отступы без поломки системных цветов темы Streamlit
st.markdown(
    """
    <style>
    .block-container {
        max-width: 740px !important;
        padding-top: 2rem !important;
        padding-bottom: 2.5rem !important;
    }

    /* Заголовок */
    h1 {
        font-size: 2.5rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.02em !important;
        line-height: 1.18 !important;
        margin-bottom: 1rem !important;
    }

    h2, h3 {
        font-size: 1.55rem !important;
        font-weight: 700 !important;
        margin-top: 0.4rem !important;
        margin-bottom: 0.6rem !important;
    }

    /* Крупные подписи над полями (цвет берётся из темы автоматически) */
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label {
        font-size: 1.18rem !important;
        font-weight: 600 !important;
        margin-bottom: 0.3rem !important;
    }

    /* Крупные поля ввода и выпадающий список */
    [data-baseweb="input"] > div,
    [data-baseweb="select"] > div {
        min-height: 3.15rem !important;
        border-radius: 10px !important;
    }
    [data-baseweb="input"] input,
    [data-baseweb="select"] span,
    [data-baseweb="select"] div {
        font-size: 1.18rem !important;
        font-weight: 500 !important;
    }

    /* Чекбоксы */
    [data-testid="stCheckbox"] {
        padding-top: 0.35rem !important;
        padding-bottom: 0.5rem !important;
    }
    [data-testid="stCheckbox"] label p {
        font-size: 1.18rem !important;
        font-weight: 600 !important;
    }

    /* Главная акцентная кнопка «Проверить» */
    [data-testid="stBaseButton-primary"] {
        background-color: #2563EB !important;
        border: 1px solid #3B82F6 !important;
        border-radius: 10px !important;
        min-height: 3.15rem !important;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3) !important;
    }
    [data-testid="stBaseButton-primary"]:hover {
        background-color: #1D4ED8 !important;
    }
    [data-testid="stBaseButton-primary"] p,
    [data-testid="stBaseButton-primary"] span {
        font-size: 1.18rem !important;
        font-weight: 700 !important;
        color: #FFFFFF !important;
    }

    /* Кнопка «Очистить» */
    [data-testid="stBaseButton-secondary"] {
        border-radius: 10px !important;
        min-height: 3.15rem !important;
    }
    [data-testid="stBaseButton-secondary"] p,
    [data-testid="stBaseButton-secondary"] span {
        font-size: 1.18rem !important;
        font-weight: 600 !important;
    }

    /* Текст и нумерованный список правил */
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li {
        font-size: 1.16rem !important;
        line-height: 1.6 !important;
    }

    /* Заголовок аккордеона «Ручной расчёт» */
    [data-testid="stExpander"] summary p {
        font-size: 1.15rem !important;
        font-weight: 600 !important;
    }

    /* Самодостаточные цветные плашки в блоке «Результат» */
    .status-card {
        border-radius: 12px;
        padding: 18px 20px;
        margin-top: 4px;
    }
    .status-neutral {
        background-color: #F1F5F9;
        border: 1.5px solid #CBD5E1;
        color: #0F172A;
    }
    .status-danger {
        background-color: #FEF2F2;
        border: 2px solid #EF4444;
        color: #7F1D1D;
    }
    .status-warning {
        background-color: #FFFBEB;
        border: 2px solid #F59E0B;
        color: #78350F;
    }
    .status-success {
        background-color: #ECFDF5;
        border: 2px solid #10B981;
        color: #064E3B;
    }

    .status-header {
        display: flex;
        align-items: center;
        gap: 10px;
        font-size: 1.28rem;
        font-weight: 800;
        margin-bottom: 10px;
    }
    .status-list {
        margin: 0 0 12px 0;
        padding-left: 22px;
        font-size: 1.12rem;
        line-height: 1.5;
    }
    .status-list li {
        margin-bottom: 5px;
    }
    .status-desc {
        font-size: 1.12rem;
        line-height: 1.5;
        margin-bottom: 12px;
    }
    .status-timer-box {
        padding-top: 12px;
        border-top: 1px solid rgba(15, 23, 42, 0.15);
    }
    .status-timer-label {
        font-size: 0.9rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        opacity: 0.85;
        margin-bottom: 2px;
    }
    .status-timer-value {
        font-size: 1.65rem;
        font-weight: 800;
        line-height: 1.25;
    }
    .status-timer-meta {
        font-size: 0.98rem;
        margin-top: 6px;
        opacity: 0.85;
    }

    /* Скрываем иконку-якорь рядом с заголовками */
    [data-testid="stHeaderActionElements"] {
        display: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

WEEKDAYS = [
    "Понедельник",
    "Вторник",
    "Среда",
    "Четверг",
    "Пятница",
    "Суббота",
    "Воскресенье",
]

# Локальный часовой пояс (UTC+5, Казахстан)
LOCAL_TZ = timezone(timedelta(hours=5))


def get_now() -> datetime:
    return datetime.now(LOCAL_TZ).replace(tzinfo=None)


def format_duration(total_seconds: int) -> str:
    total_minutes = abs(total_seconds) // 60
    days = total_minutes // (24 * 60)
    hours = (total_minutes % (24 * 60)) // 60
    minutes = total_minutes % 60

    parts = []
    if days > 0:
        parts.append(f"{days} д.")
    if hours > 0:
        parts.append(f"{hours} ч.")
    if minutes > 0 or not parts:
        parts.append(f"{minutes} мин.")
    return " ".join(parts)


# Инициализация состояния полей
if "deadline_date" not in st.session_state:
    st.session_state.deadline_date = date(2026, 11, 27)
if "deadline_time" not in st.session_state:
    st.session_state.deadline_time = time(23, 0)
if "deadline_weekday" not in st.session_state:
    st.session_state.deadline_weekday = "Понедельник"
if "check_time" not in st.session_state:
    st.session_state.check_time = True
if "checked" not in st.session_state:
    st.session_state.checked = False
if "use_custom_now" not in st.session_state:
    st.session_state.use_custom_now = False
if "custom_now_date" not in st.session_state:
    st.session_state.custom_now_date = date(2026, 11, 27)
if "custom_now_time" not in st.session_state:
    st.session_state.custom_now_time = time(14, 0)


def clear_form() -> None:
    st.session_state.deadline_date = date(2026, 11, 27)
    st.session_state.deadline_time = time(23, 0)
    st.session_state.deadline_weekday = "Понедельник"
    st.session_state.check_time = False
    st.session_state.checked = False


st.title("Проверка студенческих дедлайнов")

# Основная форма в рамке
with st.container(border=True):
    st.date_input(
        "Срок (дата)",
        key="deadline_date",
        format="DD.MM.YYYY",
    )

    st.time_input(
        "Время",
        key="deadline_time",
        step=60,
    )

    st.selectbox(
        "День недели",
        options=WEEKDAYS,
        key="deadline_weekday",
    )

    st.checkbox(
        "Проверить время",
        key="check_time",
    )

    col_check, col_clear = st.columns(2, gap="medium")
    with col_check:
        if st.button("Проверить", type="primary", use_container_width=True):
            st.session_state.checked = True
    with col_clear:
        st.button("Очистить", on_click=clear_form, use_container_width=True)

    st.subheader("Результат")

    if not st.session_state.checked:
        st.markdown(
            """
<div class="status-card status-neutral">
  <div class="status-header">🕒 Ожидание проверки</div>
  <div class="status-timer-box">
    <div class="status-timer-label">Осталось времени</div>
    <div class="status-timer-value">Нажмите «Проверить»</div>
  </div>
</div>
            """,
            unsafe_allow_html=True,
        )
    else:
        d_date: date = st.session_state.deadline_date
        d_time: time = st.session_state.deadline_time
        selected_day: str = st.session_state.deadline_weekday
        actual_day: str = WEEKDAYS[d_date.weekday()]

        if st.session_state.use_custom_now:
            now_dt = datetime.combine(
                st.session_state.custom_now_date,
                st.session_state.custom_now_time,
            )
        else:
            now_dt = get_now()

        deadline_dt = datetime.combine(d_date, d_time)
        diff_seconds = int((deadline_dt - now_dt).total_seconds())

        warnings = []
        card_class = "status-success"
        card_icon = "✅"
        card_title = f"Всё верно — {actual_day}"

        if selected_day != actual_day:
            warnings.append(
                f"Несостыковка дня недели: {d_date.strftime('%d.%m.%Y')} — это "
                f"<strong>{html.escape(actual_day)}</strong>, а в поле указан(а) "
                f"<strong>{html.escape(selected_day)}</strong>."
            )

        if st.session_state.check_time:
            if diff_seconds < 0:
                overdue_str = html.escape(format_duration(diff_seconds))
                warnings.append(
                    f"Срок сдачи уже прошёл (просрочено на <strong>{overdue_str}</strong>)."
                )
                time_status = f"0 мин. (просрочено на {overdue_str})"
            elif diff_seconds <= 3 * 3600:
                time_status = f"{html.escape(format_duration(diff_seconds))} (Скоро!)"
                if not warnings:
                    card_class = "status-warning"
                    card_icon = "⏳"
                    card_title = "Дедлайн совсем скоро (меньше 3 часов)"
            else:
                time_status = html.escape(format_duration(diff_seconds))
        else:
            time_status = "Проверка времени отключена"

        if warnings:
            card_class = "status-danger"
            card_icon = "⚠️"
            card_title = "Предупреждение!"
            details_html = (
                '<ul class="status-list">'
                + "".join(f"<li>{w}</li>" for w in warnings)
                + "</ul>"
            )
        else:
            details_html = (
                f'<div class="status-desc">'
                f"Дата <strong>{d_date.strftime('%d.%m.%Y')}</strong> и день недели "
                f"<strong>{html.escape(actual_day)}</strong> полностью совпадают."
                f"</div>"
            )

        now_caption = (
            f"Текущее время для расчёта: {now_dt.strftime('%d.%m.%Y %H:%M')} "
            f"({WEEKDAYS[now_dt.weekday()]})"
        )

        st.markdown(
            f"""
<div class="status-card {card_class}">
  <div class="status-header">{card_icon} {html.escape(card_title)}</div>
  {details_html}
  <div class="status-timer-box">
    <div class="status-timer-label">Осталось времени</div>
    <div class="status-timer-value">{time_status}</div>
    <div class="status-timer-meta">{html.escape(now_caption)}</div>
  </div>
</div>
            """,
            unsafe_allow_html=True,
        )

# Правила работы (6 пунктов)
with st.container(border=True):
    st.subheader("Правила работы")
    st.markdown(
        """
1. Программа проверяет сроки по порталу универа.
2. Сравнивает текущее время с дедлайнами.
3. Работает только как напоминание / проверка для студента.
4. **ВНИМАНИЕ:** Не меняет сроки на портале.
5. Программа: Не отправляет выполненные работы автоматически.
6. Данные **не сохраняются** на внешний сервер, всё локально.
        """
    )

# Выбор сегодняшнего времени
with st.expander("Ручной расчёт"):
    st.checkbox(
        "Использовать заданное «Сегодня» вместо системных часов",
        key="use_custom_now",
    )
    c1, c2 = st.columns(2, gap="medium")
    with c1:
        st.date_input(
            "Текущая дата (Сегодня)",
            format="DD.MM.YYYY",
            key="custom_now_date",
        )
    with c2:
        st.time_input(
            "Текущее время",
            step=60,
            key="custom_now_time",
        )
