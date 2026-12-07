from datetime import date, datetime, time, timedelta, timezone
import html
import streamlit as st

st.set_page_config(
    page_title="Проверка студенческих дедлайнов",
    page_icon="📅",
    layout="centered",
)

# Тёмная высококонтрастная палитра, крупный шрифт и цветные статусные карточки
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* 1. Базовый тёмный фон страницы */
    :root, html, body, [data-testid="stAppViewContainer"], .stApp {
        color-scheme: dark !important;
        background-color: #0B0E14 !important;
        color: #F1F5F9 !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    }

    [data-testid="stHeader"] {
        background-color: rgba(11, 14, 20, 0.85) !important;
    }

    .block-container {
        max-width: 750px !important;
        padding-top: 2rem !important;
        padding-bottom: 3rem !important;
    }

    /* 2. Крупный заголовок без лишних технических подзаголовков */
    .app-title {
        font-size: 34px !important;
        font-weight: 800 !important;
        color: #F8FAFC !important;
        letter-spacing: -0.025em !important;
        line-height: 1.18 !important;
        margin: 0 0 1.35rem 0 !important;
    }

    /* 3. Карточки с мягкими скруглениями и тонкой рамкой */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #141821 !important;
        border: 1px solid #262C3A !important;
        border-radius: 16px !important;
        padding: 20px 22px !important;
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.35) !important;
        margin-bottom: 1.25rem !important;
        box-sizing: border-box !important;
    }

    /* 4. Увеличенный шрифт подписей над полями */
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label,
    [data-testid="stWidgetLabel"] span {
        font-size: 18px !important;
        font-weight: 600 !important;
        color: #E2E8F0 !important;
        margin-bottom: 5px !important;
    }

    /* 5. Крупные поля ввода даты, времени и выпадающий список */
    [data-baseweb="input"] > div,
    [data-baseweb="base-input"],
    [data-baseweb="select"] > div {
        background-color: #1C2230 !important;
        border: 1.5px solid #334155 !important;
        border-radius: 12px !important;
        min-height: 54px !important;
        transition: border-color 0.15s ease, box-shadow 0.15s ease, background-color 0.15s ease !important;
    }

    [data-baseweb="input"] > div:focus-within,
    [data-baseweb="select"] > div:focus-within {
        background-color: #22293A !important;
        border-color: #3B82F6 !important;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.25) !important;
    }

    [data-baseweb="input"] input,
    [data-baseweb="select"] span,
    [data-baseweb="select"] div {
        font-size: 18px !important;
        font-weight: 500 !important;
        color: #F8FAFC !important;
        -webkit-text-fill-color: #F8FAFC !important;
        background-color: transparent !important;
    }

    [data-baseweb="input"] svg,
    [data-baseweb="select"] svg {
        fill: #94A3B8 !important;
        color: #94A3B8 !important;
    }

    /* Выпадающие списки и календарь */
    [data-baseweb="popover"],
    [data-baseweb="popover"] > div,
    [data-baseweb="calendar"],
    [role="listbox"] {
        background-color: #1C2230 !important;
        color: #F8FAFC !important;
        border: 1px solid #334155 !important;
        border-radius: 12px !important;
    }
    [data-baseweb="calendar"] button,
    [data-baseweb="calendar"] div,
    [role="option"] {
        font-size: 17px !important;
        color: #F1F5F9 !important;
        background-color: #1C2230 !important;
    }
    [role="option"]:hover,
    [aria-selected="true"] {
        background-color: #2563EB !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }

    /* 6. Чекбоксы с крупным шрифтом */
    [data-testid="stCheckbox"] {
        padding-top: 6px !important;
        padding-bottom: 8px !important;
    }
    [data-testid="stCheckbox"] label p,
    [data-testid="stCheckbox"] label span {
        font-size: 18px !important;
        font-weight: 600 !important;
        color: #E2E8F0 !important;
    }

    /* 7. Кнопки с крупным шрифтом в одну линию */
    [data-testid="stBaseButton-primary"] {
        background: linear-gradient(135deg, #2563EB 0%, #3B82F6 100%) !important;
        border: 1px solid #60A5FA !important;
        border-radius: 12px !important;
        min-height: 54px !important;
        box-shadow: 0 4px 14px rgba(37, 99, 235, 0.35) !important;
        transition: transform 0.15s ease, box-shadow 0.15s ease !important;
    }
    [data-testid="stBaseButton-primary"]:hover {
        background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 100%) !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 18px rgba(37, 99, 235, 0.48) !important;
    }
    [data-testid="stBaseButton-primary"] p,
    [data-testid="stBaseButton-primary"] span {
        font-size: 18px !important;
        font-weight: 700 !important;
        color: #FFFFFF !important;
    }

    [data-testid="stBaseButton-secondary"] {
        background-color: #1C2230 !important;
        border: 1.5px solid #334155 !important;
        border-radius: 12px !important;
        min-height: 54px !important;
        transition: all 0.15s ease !important;
    }
    [data-testid="stBaseButton-secondary"]:hover {
        background-color: #252D3F !important;
        border-color: #475569 !important;
        transform: translateY(-1px) !important;
    }
    [data-testid="stBaseButton-secondary"] p,
    [data-testid="stBaseButton-secondary"] span {
        font-size: 18px !important;
        font-weight: 600 !important;
        color: #E2E8F0 !important;
    }

    /* 8. Заголовок блока «Результат» */
    .result-heading {
        font-size: 20px;
        font-weight: 700;
        color: #F8FAFC;
        margin-top: 12px;
        margin-bottom: 10px;
    }

    /* 9. Цветные статусные плашки с иконками в блоке «Результат» */
    [data-testid="stMarkdownContainer"] {
        width: 100% !important;
        max-width: 100% !important;
    }
    .status-card,
    .status-card * {
        box-sizing: border-box !important;
    }
    .status-card {
        width: 100% !important;
        max-width: 100% !important;
        border-radius: 14px;
        padding: 20px 22px;
        margin: 2px 0;
        overflow-wrap: break-word;
    }

    /* Ожидание проверки */
    .status-neutral {
        background-color: #1A202C;
        border: 1.5px dashed #3B4254;
        color: #E2E8F0;
    }
    /* Красная плашка — при ошибке или просрочке */
    .status-danger {
        background-color: #2A1215;
        border: 2px solid #EF4444;
        color: #FECACA;
    }
    .status-danger .status-title,
    .status-danger .status-timer-value {
        color: #FCA5A5;
    }
    /* Янтарная плашка — если осталось меньше 3 часов */
    .status-warning {
        background-color: #271C0C;
        border: 2px solid #F59E0B;
        color: #FDE68A;
    }
    .status-warning .status-title,
    .status-warning .status-timer-value {
        color: #FCD34D;
    }
    /* Изумрудная плашка — если всё верно */
    .status-success {
        background-color: #0D261D;
        border: 2px solid #10B981;
        color: #A7F3D0;
    }
    .status-success .status-title,
    .status-success .status-timer-value {
        color: #6EE7B7;
    }

    .status-top {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 10px;
    }
    .status-icon {
        font-size: 24px;
        line-height: 1;
    }
    .status-title {
        font-size: 21px;
        font-weight: 800;
        line-height: 1.25;
    }
    .status-list {
        margin: 0 0 14px 0;
        padding-left: 22px;
        font-size: 17px;
        line-height: 1.55;
    }
    .status-list li {
        margin-bottom: 6px;
    }
    .status-desc {
        font-size: 17px;
        line-height: 1.55;
        margin-bottom: 14px;
    }
    .status-timer {
        padding-top: 12px;
        border-top: 1px solid rgba(255, 255, 255, 0.14);
    }
    .status-timer-label {
        font-size: 14px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #94A3B8;
        margin-bottom: 4px;
    }
    .status-timer-value {
        font-size: 29px;
        font-weight: 800;
        letter-spacing: -0.02em;
        line-height: 1.2;
    }
    .status-timer-meta {
        font-size: 15px;
        font-weight: 500;
        margin-top: 6px;
        opacity: 0.88;
    }

    /* 10. Информационная карточка «Правила работы» */
    .rules-header {
        font-size: 20px;
        font-weight: 700;
        color: #F8FAFC;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .rule-item {
        display: flex;
        align-items: flex-start;
        gap: 12px;
        padding: 10px 0;
        border-bottom: 1px solid #222836;
        font-size: 17px;
        line-height: 1.5;
        color: #CBD5E1;
    }
    .rule-item:last-child {
        border-bottom: none;
        padding-bottom: 2px;
    }
    .rule-num {
        flex-shrink: 0;
        width: 28px;
        height: 28px;
        border-radius: 8px;
        background-color: #1E293B;
        border: 1px solid #334155;
        color: #60A5FA;
        font-size: 15px;
        font-weight: 700;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-top: 1px;
    }

    /* 11. Аккордеон «Ручной расчёт» */
    [data-testid="stExpander"] {
        background-color: #141821 !important;
        border: 1px solid #262C3A !important;
        border-radius: 16px !important;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.25) !important;
    }
    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary p,
    [data-testid="stExpander"] summary span {
        font-size: 17px !important;
        font-weight: 600 !important;
        color: #E2E8F0 !important;
    }
    [data-testid="stExpander"] summary svg {
        fill: #94A3B8 !important;
        color: #94A3B8 !important;
    }

    /* Скрываем системные якоря рядом с заголовками */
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


# Автоматическая активация ручного расчёта при изменении даты или времени «Сегодня»
def enable_custom_now() -> None:
    st.session_state.use_custom_now = True
    st.session_state.checked = True


def clear_form() -> None:
    st.session_state.deadline_date = date(2026, 11, 27)
    st.session_state.deadline_time = time(23, 0)
    st.session_state.deadline_weekday = "Понедельник"
    st.session_state.check_time = False
    st.session_state.use_custom_now = False
    st.session_state.checked = False


# Заголовок страницы (без технического подзаголовка)
st.markdown(
    '<h1 class="app-title">Проверка студенческих дедлайнов</h1>',
    unsafe_allow_html=True,
)

# Центральная карточка с формой и блоком «Результат»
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

    st.markdown('<div class="result-heading">Результат</div>', unsafe_allow_html=True)

    if not st.session_state.checked:
        st.markdown(
            """
<div class="status-card status-neutral">
  <div class="status-top">
    <span class="status-icon">🕒</span>
    <span class="status-title">Ожидание проверки</span>
  </div>
  <div class="status-timer">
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
                    f"Дедлайн уже прошёл (просрочено на <strong>{overdue_str}</strong>)."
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
            details_block = (
                '<ul class="status-list">'
                + "".join(f"<li>{w}</li>" for w in warnings)
                + "</ul>"
            )
        else:
            details_block = (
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
  <div class="status-top">
    <span class="status-icon">{card_icon}</span>
    <span class="status-title">{html.escape(card_title)}</span>
  </div>
  {details_block}
  <div class="status-timer">
    <div class="status-timer-label">Осталось времени</div>
    <div class="status-timer-value">{time_status}</div>
    <div class="status-timer-meta">{html.escape(now_caption)}</div>
  </div>
</div>
            """,
            unsafe_allow_html=True,
        )

# Отдельная информационная карточка «Правила работы»
with st.container(border=True):
    st.markdown(
        """
<div class="rules-header">📌 Правила работы</div>
<div class="rule-item">
  <div class="rule-num">1</div>
  <div>Программа проверяет сроки по порталу университета.</div>
</div>
<div class="rule-item">
  <div class="rule-num">2</div>
  <div>Сравнивает текущее время с дедлайнами.</div>
</div>
<div class="rule-item">
  <div class="rule-num">3</div>
  <div>Работает только как напоминание и проверка для студента.</div>
</div>
<div class="rule-item">
  <div class="rule-num">4</div>
  <div><strong>ВНИМАНИЕ:</strong> не меняет сроки на портале.</div>
</div>
<div class="rule-item">
  <div class="rule-num">5</div>
  <div>Программа не отправляет выполненные работы автоматически.</div>
</div>
<div class="rule-item">
  <div class="rule-num">6</div>
  <div>Данные не сохраняются на внешний сервер — всё работает локально в браузере.</div>
</div>
        """,
        unsafe_allow_html=True,
    )

# Блок «Ручной расчёт» с автоактивацией при изменении даты или времени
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
            on_change=enable_custom_now,
        )
    with c2:
        st.time_input(
            "Текущее время",
            step=60,
            key="custom_now_time",
            on_change=enable_custom_now,
        )
