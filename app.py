from datetime import date, datetime, time, timedelta, timezone
import html
import streamlit as st

st.set_page_config(
    page_title="Проверка студенческих дедлайнов",
    page_icon="📅",
    layout="centered",
)

# Минималистичный дизайн: чёрные карточки с тонкими рамками на светло-сером фоне
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* 1. Светло-серый фон страницы и базовый тёмный текст */
    html, body, [data-testid="stAppViewContainer"], .stApp {
        background-color: #ECEFF4 !important;
        color: #0F172A !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    }

    [data-testid="stHeader"] {
        background-color: rgba(236, 239, 244, 0.85) !important;
    }

    .block-container {
        max-width: 740px !important;
        padding-top: 2.2rem !important;
        padding-bottom: 3rem !important;
    }

    /* 2. Заголовок на светло-сером фоне (высокий контраст тёмного текста) */
    .page-header {
        margin-bottom: 1.5rem;
    }
    .page-badge {
        display: inline-block;
        font-size: 14px;
        font-weight: 700;
        color: #0F172A;
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        padding: 5px 14px;
        border-radius: 999px;
        margin-bottom: 10px;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.05);
    }
    .page-title {
        font-size: 34px !important;
        font-weight: 800 !important;
        color: #0F172A !important;
        letter-spacing: -0.025em !important;
        line-height: 1.18 !important;
        margin: 0 !important;
    }

    /* 3. Чёрные карточки с мягкими скруглениями и тонкой рамкой */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #111318 !important;
        border: 1px solid #27272A !important;
        border-radius: 18px !important;
        padding: 18px 20px !important;
        box-shadow: 0 12px 28px rgba(15, 23, 42, 0.14), 0 2px 6px rgba(15, 23, 42, 0.08) !important;
        margin-bottom: 1.25rem !important;
    }

    /* 4. Крупные светлые подписи полей внутри чёрных карточек */
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label {
        font-size: 18px !important;
        font-weight: 600 !important;
        color: #F8FAFC !important;
        margin-bottom: 6px !important;
    }

    /* 5. Светлые поля ввода с чётким тёмным текстом и крупным шрифтом */
    [data-baseweb="input"] > div,
    [data-baseweb="base-input"],
    [data-baseweb="select"] > div {
        background-color: #F8FAFC !important;
        border: 1.5px solid #CBD5E1 !important;
        border-radius: 12px !important;
        min-height: 52px !important;
        transition: border-color 0.15s ease, box-shadow 0.15s ease, background-color 0.15s ease !important;
    }

    [data-baseweb="input"] > div:focus-within,
    [data-baseweb="select"] > div:focus-within {
        background-color: #FFFFFF !important;
        border-color: #3B82F6 !important;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.35) !important;
    }

    [data-baseweb="input"] input,
    [data-baseweb="select"] span,
    [data-baseweb="select"] div {
        font-size: 18px !important;
        font-weight: 600 !important;
        color: #0F172A !important;
        -webkit-text-fill-color: #0F172A !important;
        background-color: transparent !important;
    }

    [data-baseweb="input"] svg,
    [data-baseweb="select"] svg {
        fill: #0F172A !important;
        color: #0F172A !important;
    }

    /* Выпадающее меню списка (светлый фон + тёмный текст) */
    [data-baseweb="popover"],
    [data-baseweb="popover"] ul,
    [role="listbox"] {
        background-color: #FFFFFF !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 12px !important;
    }
    [role="option"] {
        font-size: 17px !important;
        font-weight: 500 !important;
        color: #0F172A !important;
        background-color: #FFFFFF !important;
    }
    [role="option"]:hover,
    [aria-selected="true"] {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
    }

    /* 6. Чекбоксы */
    [data-testid="stCheckbox"] {
        padding-top: 6px !important;
        padding-bottom: 8px !important;
    }
    [data-testid="stCheckbox"] label p {
        font-size: 18px !important;
        font-weight: 600 !important;
        color: #F8FAFC !important;
    }

    /* 7. Кнопки в одну линию с крупным шрифтом */
    /* Главная акцентная кнопка «Проверить» */
    [data-testid="stBaseButton-primary"] {
        background: linear-gradient(135deg, #2563EB 0%, #3B82F6 100%) !important;
        border: 1px solid #60A5FA !important;
        border-radius: 12px !important;
        min-height: 52px !important;
        box-shadow: 0 4px 14px rgba(37, 99, 235, 0.45) !important;
        transition: transform 0.15s ease, box-shadow 0.15s ease !important;
    }
    [data-testid="stBaseButton-primary"]:hover {
        background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 100%) !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 20px rgba(37, 99, 235, 0.6) !important;
    }
    [data-testid="stBaseButton-primary"] p {
        font-size: 18px !important;
        font-weight: 700 !important;
        color: #FFFFFF !important;
    }

    /* Кнопка «Очистить» (светлый фон + тёмный текст) */
    [data-testid="stBaseButton-secondary"] {
        background-color: #F8FAFC !important;
        border: 1.5px solid #CBD5E1 !important;
        border-radius: 12px !important;
        min-height: 52px !important;
        transition: all 0.15s ease !important;
    }
    [data-testid="stBaseButton-secondary"]:hover {
        background-color: #FFFFFF !important;
        border-color: #94A3B8 !important;
        transform: translateY(-1px) !important;
    }
    [data-testid="stBaseButton-secondary"] p {
        font-size: 18px !important;
        font-weight: 700 !important;
        color: #0F172A !important;
    }

    /* 8. Заголовок блока «Результат» */
    .result-section-title {
        font-size: 20px;
        font-weight: 700;
        color: #F8FAFC;
        margin-top: 10px;
        margin-bottom: 10px;
    }

    /* 9. Цветные статусные плашки с иконками (тёмный текст на светлом фоне) */
    .status-banner {
        border-radius: 14px;
        padding: 20px 22px;
        margin-top: 4px;
        transition: all 0.2s ease;
    }
    .status-neutral {
        background-color: #F8FAFC;
        border: 2px solid #CBD5E1;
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

    .status-top {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 12px;
    }
    .status-icon-pill {
        width: 38px;
        height: 38px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
        flex-shrink: 0;
        background-color: rgba(255, 255, 255, 0.85);
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.08);
    }
    .status-heading {
        font-size: 21px;
        font-weight: 800;
        line-height: 1.25;
    }
    .status-details {
        font-size: 17px;
        line-height: 1.55;
        margin-bottom: 14px;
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

    .status-time-panel {
        padding-top: 14px;
        border-top: 1.5px solid rgba(15, 23, 42, 0.12);
    }
    .status-time-label {
        font-size: 14px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        opacity: 0.8;
        margin-bottom: 4px;
    }
    .status-time-main {
        font-size: 28px;
        font-weight: 800;
        letter-spacing: -0.02em;
        line-height: 1.2;
    }
    .status-time-sub {
        font-size: 15px;
        font-weight: 500;
        margin-top: 8px;
        opacity: 0.85;
    }

    /* 10. Чёрная карточка «Правила работы» */
    .rules-heading {
        font-size: 21px;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 14px;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    .rule-row {
        display: flex;
        align-items: flex-start;
        gap: 14px;
        padding: 10px 0;
        border-bottom: 1px solid #27272A;
        font-size: 17px;
        line-height: 1.5;
        color: #E2E8F0;
    }
    .rule-row:last-child {
        border-bottom: none;
        padding-bottom: 2px;
    }
    .rule-badge {
        flex-shrink: 0;
        width: 28px;
        height: 28px;
        border-radius: 8px;
        background-color: #F8FAFC;
        color: #0F172A;
        font-size: 15px;
        font-weight: 800;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-top: 1px;
    }

    /* 11. Чёрный аккордеон «Ручной расчёт» */
    [data-testid="stExpander"] {
        background-color: #111318 !important;
        border: 1px solid #27272A !important;
        border-radius: 16px !important;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.1) !important;
    }
    [data-testid="stExpander"] summary p {
        font-size: 17px !important;
        font-weight: 600 !important;
        color: #F8FAFC !important;
    }
    [data-testid="stExpander"] summary svg {
        fill: #F8FAFC !important;
        color: #F8FAFC !important;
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


# Заголовок на светло-сером фоне
st.markdown(
    """
<div class="page-header">
  <div class="page-badge">📅 Контроль сроков сдачи</div>
  <h1 class="page-title">Проверка студенческих дедлайнов</h1>
</div>
    """,
    unsafe_allow_html=True,
)

# Главная чёрная карточка с формой и блоком «Результат»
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

    st.markdown('<div class="result-section-title">Результат</div>', unsafe_allow_html=True)

    if not st.session_state.checked:
        st.markdown(
            """
<div class="status-banner status-neutral">
  <div class="status-top">
    <div class="status-icon-pill">🕒</div>
    <div class="status-heading">Ожидание проверки</div>
  </div>
  <div class="status-time-panel">
    <div class="status-time-label">Осталось времени</div>
    <div class="status-time-main">Нажмите «Проверить»</div>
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
        banner_class = "status-success"
        banner_icon = "✅"
        banner_title = f"Всё верно — {actual_day}"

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
                    banner_class = "status-warning"
                    banner_icon = "⏳"
                    banner_title = "Дедлайн совсем скоро (меньше 3 часов)"
            else:
                time_status = html.escape(format_duration(diff_seconds))
        else:
            time_status = "Проверка времени отключена"

        if warnings:
            banner_class = "status-danger"
            banner_icon = "⚠️"
            banner_title = "Предупреждение!"
            details_block = (
                '<ul class="status-list">'
                + "".join(f"<li>{w}</li>" for w in warnings)
                + "</ul>"
            )
        else:
            details_block = (
                f'<div class="status-details">'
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
<div class="status-banner {banner_class}">
  <div class="status-top">
    <div class="status-icon-pill">{banner_icon}</div>
    <div class="status-heading">{html.escape(banner_title)}</div>
  </div>
  {details_block}
  <div class="status-time-panel">
    <div class="status-time-label">Осталось времени</div>
    <div class="status-time-main">{time_status}</div>
    <div class="status-time-sub">{html.escape(now_caption)}</div>
  </div>
</div>
            """,
            unsafe_allow_html=True,
        )

# Чёрная карточка «Правила работы»
with st.container(border=True):
    st.markdown(
        """
<div class="rules-heading">📌 Правила работы</div>
<div class="rule-row">
  <div class="rule-badge">1</div>
  <div>Программа проверяет сроки по порталу универа.</div>
</div>
<div class="rule-row">
  <div class="rule-badge">2</div>
  <div>Сравнивает текущее время с дедлайнами.</div>
</div>
<div class="rule-row">
  <div class="rule-badge">3</div>
  <div>Работает только как напоминание / проверка для студента.</div>
</div>
<div class="rule-row">
  <div class="rule-badge">4</div>
  <div><strong>ВНИМАНИЕ:</strong> Не меняет сроки на портале.</div>
</div>
<div class="rule-row">
  <div class="rule-badge">5</div>
  <div>Программа: Не отправляет выполненные работы автоматически.</div>
</div>
<div class="rule-row">
  <div class="rule-badge">6</div>
  <div>Данные <strong>не сохраняются</strong> на внешний сервер, всё локально.</div>
</div>
        """,
        unsafe_allow_html=True,
    )

# Чёрный блок «Ручной расчёт» для подстановки даты и времени «Сегодня»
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
