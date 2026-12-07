from datetime import date, datetime, time, timedelta, timezone
import html
import streamlit as st

st.set_page_config(
    page_title="Проверка студенческих дедлайнов",
    page_icon="📅",
    layout="centered",
)

# Единая высококонтрастная палитра (Soft Alabaster & Deep Obsidian) в духе Notion
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* 1. Базовый фон и защита от конфликтов системной темы браузера */
    :root, html, body, [data-testid="stAppViewContainer"], .stApp {
        color-scheme: light !important;
        background-color: #F4F5F7 !important;
        color: #111827 !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    }

    [data-testid="stHeader"] {
        background-color: rgba(244, 245, 247, 0.85) !important;
    }

    .block-container {
        max-width: 740px !important;
        padding-top: 2rem !important;
        padding-bottom: 3rem !important;
    }

    /* 2. Заголовок страницы */
    .app-header {
        margin-bottom: 1.4rem;
    }
    .app-pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        font-size: 13px;
        font-weight: 700;
        color: #1D4ED8;
        background-color: #EFF6FF;
        border: 1px solid #BFDBFE;
        padding: 5px 13px;
        border-radius: 999px;
        margin-bottom: 10px;
        letter-spacing: 0.01em;
    }
    .app-title {
        font-size: 33px !important;
        font-weight: 800 !important;
        color: #0F172A !important;
        letter-spacing: -0.025em !important;
        line-height: 1.18 !important;
        margin: 0 !important;
    }

    /* 3. Карточки с мягкими скруглениями, тонкими границами и лёгкой тенью */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 16px !important;
        padding: 18px 20px !important;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.03), 0 10px 24px rgba(15, 23, 42, 0.04) !important;
        margin-bottom: 1.2rem !important;
        box-sizing: border-box !important;
    }

    /* 4. Крупные контрастные подписи полей */
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label,
    [data-testid="stWidgetLabel"] span {
        font-size: 17px !important;
        font-weight: 600 !important;
        color: #111827 !important;
        margin-bottom: 4px !important;
    }

    /* 5. Поля ввода даты, времени и выпадающий список */
    [data-baseweb="input"] > div,
    [data-baseweb="base-input"],
    [data-baseweb="select"] > div {
        background-color: #F8FAFC !important;
        border: 1.5px solid #CBD5E1 !important;
        border-radius: 12px !important;
        min-height: 50px !important;
        transition: border-color 0.15s ease, box-shadow 0.15s ease, background-color 0.15s ease !important;
    }

    [data-baseweb="input"] > div:focus-within,
    [data-baseweb="select"] > div:focus-within {
        background-color: #FFFFFF !important;
        border-color: #2563EB !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14) !important;
    }

    [data-baseweb="input"] input,
    [data-baseweb="select"] span,
    [data-baseweb="select"] div {
        font-size: 17px !important;
        font-weight: 500 !important;
        color: #0F172A !important;
        -webkit-text-fill-color: #0F172A !important;
        background-color: transparent !important;
    }

    [data-baseweb="input"] svg,
    [data-baseweb="select"] svg {
        fill: #334155 !important;
        color: #334155 !important;
    }

    /* Выпадающие меню календаря и списка */
    [data-baseweb="popover"],
    [data-baseweb="popover"] > div,
    [data-baseweb="calendar"],
    [role="listbox"] {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 12px !important;
    }
    [data-baseweb="calendar"] button,
    [data-baseweb="calendar"] div,
    [role="option"] {
        font-size: 16px !important;
        color: #0F172A !important;
        background-color: #FFFFFF !important;
    }
    [role="option"]:hover,
    [aria-selected="true"] {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
        font-weight: 600 !important;
    }

    /* 6. Чекбокс */
    [data-testid="stCheckbox"] {
        padding-top: 4px !important;
        padding-bottom: 6px !important;
    }
    [data-testid="stCheckbox"] label p,
    [data-testid="stCheckbox"] label span {
        font-size: 17px !important;
        font-weight: 600 !important;
        color: #111827 !important;
    }

    /* 7. Кнопки в одну линию: главная акцентная «Проверить» и спокойная «Очистить» */
    [data-testid="stBaseButton-primary"] {
        background: linear-gradient(135deg, #2563EB 0%, #4F46E5 100%) !important;
        border: none !important;
        border-radius: 12px !important;
        min-height: 50px !important;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.28) !important;
        transition: transform 0.15s ease, box-shadow 0.15s ease !important;
    }
    [data-testid="stBaseButton-primary"]:hover {
        background: linear-gradient(135deg, #1D4ED8 0%, #4338CA 100%) !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 16px rgba(37, 99, 235, 0.36) !important;
    }
    [data-testid="stBaseButton-primary"] p,
    [data-testid="stBaseButton-primary"] span {
        font-size: 17px !important;
        font-weight: 700 !important;
        color: #FFFFFF !important;
    }

    [data-testid="stBaseButton-secondary"] {
        background-color: #FFFFFF !important;
        border: 1.5px solid #CBD5E1 !important;
        border-radius: 12px !important;
        min-height: 50px !important;
        transition: all 0.15s ease !important;
    }
    [data-testid="stBaseButton-secondary"]:hover {
        background-color: #F8FAFC !important;
        border-color: #94A3B8 !important;
        transform: translateY(-1px) !important;
    }
    [data-testid="stBaseButton-secondary"] p,
    [data-testid="stBaseButton-secondary"] span {
        font-size: 17px !important;
        font-weight: 600 !important;
        color: #1E293B !important;
    }

    /* 8. Заголовок блока «Результат» */
    .result-heading {
        font-size: 19px;
        font-weight: 700;
        color: #0F172A;
        margin-top: 10px;
        margin-bottom: 10px;
    }

    /* 9. Статусные плашки результата (строго в пределах ширины карточки) */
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
        padding: 18px 20px;
        margin: 2px 0;
        overflow-wrap: break-word;
    }

    /* Нейтральное ожидание */
    .status-neutral {
        background-color: #F8FAFC;
        border: 1.5px dashed #CBD5E1;
        color: #334155;
    }
    /* Тревожный стиль ошибки (несостыковка дня недели или просрочка) */
    .status-danger {
        background-color: #FEF2F2;
        border: 2px solid #EF4444;
        color: #7F1D1D;
    }
    /* Предупреждение о скором дедлайне */
    .status-warning {
        background-color: #FFFBEB;
        border: 2px solid #F59E0B;
        color: #78350F;
    }
    /* Спокойный успешный статус */
    .status-success {
        background-color: #F0FDF4;
        border: 2px solid #22C55E;
        color: #14532D;
    }

    .status-top {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 10px;
    }
    .status-icon {
        font-size: 22px;
        line-height: 1;
    }
    .status-title {
        font-size: 20px;
        font-weight: 800;
        line-height: 1.25;
    }
    .status-list {
        margin: 0 0 14px 0;
        padding-left: 22px;
        font-size: 16px;
        line-height: 1.55;
    }
    .status-list li {
        margin-bottom: 5px;
    }
    .status-desc {
        font-size: 16px;
        line-height: 1.55;
        margin-bottom: 14px;
    }
    .status-timer {
        padding-top: 12px;
        border-top: 1px solid rgba(15, 23, 42, 0.12);
    }
    .status-timer-label {
        font-size: 13px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        opacity: 0.8;
        margin-bottom: 3px;
    }
    .status-timer-value {
        font-size: 27px;
        font-weight: 800;
        letter-spacing: -0.02em;
        line-height: 1.2;
    }
    .status-timer-meta {
        font-size: 14px;
        font-weight: 500;
        margin-top: 6px;
        opacity: 0.85;
    }

    /* 10. Информационная карточка «Правила работы» */
    .rules-header {
        font-size: 19px;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .rule-item {
        display: flex;
        align-items: flex-start;
        gap: 12px;
        padding: 9px 0;
        border-bottom: 1px solid #F1F5F9;
        font-size: 16px;
        line-height: 1.5;
        color: #1E293B;
    }
    .rule-item:last-child {
        border-bottom: none;
        padding-bottom: 2px;
    }
    .rule-num {
        flex-shrink: 0;
        width: 26px;
        height: 26px;
        border-radius: 8px;
        background-color: #EFF6FF;
        border: 1px solid #BFDBFE;
        color: #1D4ED8;
        font-size: 14px;
        font-weight: 700;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-top: 1px;
    }

    /* 11. Аккордеон «Ручной расчёт» */
    [data-testid="stExpander"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 16px !important;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.03) !important;
    }
    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary p,
    [data-testid="stExpander"] summary span {
        font-size: 16px !important;
        font-weight: 600 !important;
        color: #1E293B !important;
    }
    [data-testid="stExpander"] summary svg {
        fill: #1E293B !important;
        color: #1E293B !important;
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


def clear_form() -> None:
    st.session_state.deadline_date = date(2026, 11, 27)
    st.session_state.deadline_time = time(23, 0)
    st.session_state.deadline_weekday = "Понедельник"
    st.session_state.check_time = False
    st.session_state.checked = False


# Заголовок страницы
st.markdown(
    """
<div class="app-header">
  <div class="app-pill">📅 Учебный помощник</div>
  <h1 class="app-title">Проверка студенческих дедлайнов</h1>
</div>
    """,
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

# Дополнительный блок для проверки расчёта на любую заданную дату/время
with st.expander("Ручной расчёт (проверка на заданную дату)"):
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
