from datetime import date, datetime, time, timedelta, timezone
import html
import streamlit as st

st.set_page_config(
    page_title="Проверка студенческих дедлайнов",
    page_icon="📅",
    layout="centered",
)

# Минималистичный светлый дизайн в стиле Notion с высоким контрастом
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* 1. Базовый фон страницы и шрифт (принудительная светлая тема) */
    html, body, [data-testid="stAppViewContainer"], .stApp {
        background-color: #F8FAFC !important;
        color: #0F172A !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    }

    [data-testid="stHeader"] {
        background-color: rgba(248, 250, 252, 0.85) !important;
    }

    .block-container {
        max-width: 720px !important;
        padding-top: 2.2rem !important;
        padding-bottom: 3rem !important;
    }

    /* 2. Заголовок страницы */
    .notion-header {
        margin-bottom: 1.5rem;
    }
    .notion-badge {
        display: inline-block;
        font-size: 13px;
        font-weight: 600;
        color: #2563EB;
        background-color: #EFF6FF;
        border: 1px solid #BFDBFE;
        padding: 4px 12px;
        border-radius: 999px;
        margin-bottom: 10px;
        letter-spacing: 0.01em;
    }
    .notion-title {
        font-size: 32px !important;
        font-weight: 800 !important;
        color: #0F172A !important;
        letter-spacing: -0.025em !important;
        line-height: 1.2 !important;
        margin: 0 !important;
    }

    /* 3. Белые карточки с тонкой рамкой и скруглением 14px */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 14px !important;
        padding: 12px 14px !important;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04), 0 6px 16px rgba(15, 23, 42, 0.03) !important;
        margin-bottom: 1rem !important;
    }

    /* 4. Подписи полей (16–17 px, тёмно-графитовый #0F172A) */
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label {
        font-size: 16px !important;
        font-weight: 600 !important;
        color: #0F172A !important;
        margin-bottom: 4px !important;
    }

    /* 5. Поля ввода (дата, время, выпадающий список) */
    [data-baseweb="input"] > div,
    [data-baseweb="base-input"],
    [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 1.5px solid #CBD5E1 !important;
        border-radius: 10px !important;
        min-height: 48px !important;
        transition: border-color 0.15s ease, box-shadow 0.15s ease !important;
    }

    [data-baseweb="input"] > div:focus-within,
    [data-baseweb="select"] > div:focus-within {
        border-color: #2563EB !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12) !important;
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
        fill: #475569 !important;
        color: #475569 !important;
    }

    /* Выпадающее меню списка */
    [data-baseweb="popover"],
    [data-baseweb="popover"] ul,
    [role="listbox"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 10px !important;
    }
    [role="option"] {
        font-size: 16px !important;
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
        padding-top: 4px !important;
        padding-bottom: 6px !important;
    }
    [data-testid="stCheckbox"] label p {
        font-size: 17px !important;
        font-weight: 500 !important;
        color: #0F172A !important;
    }

    /* 7. Кнопки в одну линию: «Проверить» и «Очистить» */
    [data-testid="stBaseButton-primary"] {
        background-color: #2563EB !important;
        border: 1px solid #2563EB !important;
        border-radius: 10px !important;
        min-height: 48px !important;
        box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25) !important;
        transition: all 0.15s ease !important;
    }
    [data-testid="stBaseButton-primary"]:hover {
        background-color: #1D4ED8 !important;
        border-color: #1D4ED8 !important;
        transform: translateY(-1px) !important;
    }
    [data-testid="stBaseButton-primary"] p {
        font-size: 17px !important;
        font-weight: 600 !important;
        color: #FFFFFF !important;
    }

    [data-testid="stBaseButton-secondary"] {
        background-color: #FFFFFF !important;
        border: 1.5px solid #CBD5E1 !important;
        border-radius: 10px !important;
        min-height: 48px !important;
        transition: all 0.15s ease !important;
    }
    [data-testid="stBaseButton-secondary"]:hover {
        background-color: #F1F5F9 !important;
        border-color: #94A3B8 !important;
    }
    [data-testid="stBaseButton-secondary"] p {
        font-size: 17px !important;
        font-weight: 600 !important;
        color: #0F172A !important;
    }

    /* 8. Заголовки секций внутри карточек */
    .section-label {
        font-size: 18px;
        font-weight: 700;
        color: #0F172A;
        margin-top: 8px;
        margin-bottom: 10px;
    }

    /* 9. Статусные карточки блока «Результат» */
    .result-card {
        border-radius: 12px;
        padding: 18px 20px;
        margin-top: 4px;
        transition: all 0.2s ease;
    }
    .result-neutral {
        background-color: #F8FAFC;
        border: 1.5px dashed #CBD5E1;
        color: #334155;
    }
    .result-red {
        background-color: #FEF2F2;
        border: 1.5px solid #FCA5A5;
        color: #7F1D1D;
    }
    .result-yellow {
        background-color: #FFFBEB;
        border: 1.5px solid #FCD34D;
        color: #78350F;
    }
    .result-green {
        background-color: #F0FDF4;
        border: 1.5px solid #86EFAC;
        color: #14532D;
    }

    .result-header {
        display: flex;
        align-items: center;
        gap: 10px;
        font-size: 19px;
        font-weight: 700;
        margin-bottom: 10px;
    }
    .result-icon {
        font-size: 22px;
        line-height: 1;
    }
    .result-list {
        margin: 0 0 14px 0;
        padding-left: 22px;
        font-size: 16px;
        line-height: 1.55;
    }
    .result-list li {
        margin-bottom: 6px;
    }
    .result-time-box {
        padding-top: 12px;
        border-top: 1px solid rgba(15, 23, 42, 0.10);
    }
    .result-time-caption {
        font-size: 14px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        opacity: 0.8;
        margin-bottom: 2px;
    }
    .result-time-value {
        font-size: 25px;
        font-weight: 800;
        letter-spacing: -0.02em;
        line-height: 1.25;
    }
    .result-meta {
        font-size: 14px;
        margin-top: 8px;
        opacity: 0.85;
    }

    /* 10. Информационная карточка «Правила работы» */
    .rules-title {
        font-size: 19px;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 14px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .rule-item {
        display: flex;
        align-items: flex-start;
        gap: 12px;
        padding: 8px 0;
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
        border-radius: 7px;
        background-color: #F1F5F9;
        color: #334155;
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
        border-radius: 14px !important;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03) !important;
    }
    [data-testid="stExpander"] summary p {
        font-size: 16px !important;
        font-weight: 600 !important;
        color: #334155 !important;
    }

    /* Скрываем стандартные якоря у заголовков */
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


# Инициализация состояния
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


# Заголовок в стиле Notion
st.markdown(
    """
<div class="notion-header">
  <div class="notion-badge">📅 Учебный трекер</div>
  <h1 class="notion-title">Проверка студенческих дедлайнов</h1>
</div>
    """,
    unsafe_allow_html=True,
)

# Центральная карточка с формой и результатом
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

    st.markdown('<div class="section-label">Результат</div>', unsafe_allow_html=True)

    if not st.session_state.checked:
        st.markdown(
            """
<div class="result-card result-neutral">
  <div class="result-header">
    <span class="result-icon">🕒</span>
    <span>Ожидание проверки</span>
  </div>
  <div class="result-time-box">
    <div class="result-time-caption">Осталось времени</div>
    <div class="result-time-value">Нажмите «Проверить»</div>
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
        status_theme = "result-green"
        status_icon = "✅"
        status_title = f"Всё верно — {actual_day}"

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
                    status_theme = "result-yellow"
                    status_icon = "⏳"
                    status_title = "Дедлайн совсем скоро (меньше 3 часов)"
            else:
                time_status = html.escape(format_duration(diff_seconds))
        else:
            time_status = "Проверка времени отключена"

        if warnings:
            status_theme = "result-red"
            status_icon = "⚠️"
            status_title = "Предупреждение!"
            details_html = (
                '<ul class="result-list">'
                + "".join(f"<li>{w}</li>" for w in warnings)
                + "</ul>"
            )
        else:
            details_html = (
                f'<div style="font-size: 16px; margin-bottom: 12px;">'
                f"Дата <strong>{d_date.strftime('%d.%m.%Y')}</strong> и день недели "
                f"<strong>{html.escape(actual_day)}</strong> полностью совпадают."
                f"</div>"
            )

        now_caption = (
            f"Точка отсчёта: {now_dt.strftime('%d.%m.%Y %H:%M')} "
            f"({WEEKDAYS[now_dt.weekday()]})"
        )

        st.markdown(
            f"""
<div class="result-card {status_theme}">
  <div class="result-header">
    <span class="result-icon">{status_icon}</span>
    <span>{html.escape(status_title)}</span>
  </div>
  {details_html}
  <div class="result-time-box">
    <div class="result-time-caption">Осталось времени</div>
    <div class="result-time-value">{time_status}</div>
    <div class="result-meta">{html.escape(now_caption)}</div>
  </div>
</div>
            """,
            unsafe_allow_html=True,
        )

# Информационная карточка «Правила работы»
with st.container(border=True):
    st.markdown(
        """
<div class="rules-title">📌 Правила работы</div>
<div class="rule-item">
  <div class="rule-num">1</div>
  <div>Программа проверяет сроки по порталу универа.</div>
</div>
<div class="rule-item">
  <div class="rule-num">2</div>
  <div>Сравнивает текущее время с дедлайнами.</div>
</div>
<div class="rule-item">
  <div class="rule-num">3</div>
  <div>Работает только как напоминание / проверка для студента.</div>
</div>
<div class="rule-item">
  <div class="rule-num">4</div>
  <div><strong>ВНИМАНИЕ:</strong> Не меняет сроки на портале.</div>
</div>
<div class="rule-item">
  <div class="rule-num">5</div>
  <div>Программа: Не отправляет выполненные работы автоматически.</div>
</div>
<div class="rule-item">
  <div class="rule-num">6</div>
  <div>Данные <strong>не сохраняются</strong> на внешний сервер, всё локально.</div>
</div>
        """,
        unsafe_allow_html=True,
    )

# Блок выбора сегодняшней даты и времени для проверки расчёта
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
