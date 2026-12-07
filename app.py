from datetime import date, datetime, time, timedelta, timezone
import streamlit as st

st.set_page_config(
    page_title="Проверка студенческих дедлайнов",
    page_icon="📅",
    layout="centered",
)

# Стилизация: крупный читаемый шрифт, плавные рамки и аккуратные отступы
st.markdown(
    """
    <style>
    /* Убираем лишний верхний отступ страницы */
    .block-container {
        padding-top: 2.2rem !important;
        padding-bottom: 2.5rem !important;
        max-width: 760px !important;
    }

    /* Главный заголовок */
    h1 {
        font-size: 2.7rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.02em !important;
        margin-bottom: 1.2rem !important;
        line-height: 1.15 !important;
    }

    /* Подзаголовки (Правила работы) */
    h2, h3 {
        font-size: 1.75rem !important;
        font-weight: 700 !important;
        margin-bottom: 0.75rem !important;
    }

    /* Подписи над полями ввода */
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label {
        font-size: 1.25rem !important;
        font-weight: 600 !important;
        margin-bottom: 0.3rem !important;
    }

    /* Поля ввода даты, времени и выпадающий список */
    [data-baseweb="input"] input,
    [data-baseweb="select"] > div {
        font-size: 1.25rem !important;
        min-height: 3.2rem !important;
        border-radius: 12px !important;
    }

    /* Текст внутри выпадающего списка */
    [data-baseweb="select"] span,
    [data-baseweb="select"] div {
        font-size: 1.25rem !important;
    }

    /* Чекбокс «Проверить время» */
    [data-testid="stCheckbox"] {
        margin-top: 0.4rem !important;
        margin-bottom: 0.6rem !important;
    }
    [data-testid="stCheckbox"] label p {
        font-size: 1.25rem !important;
        font-weight: 600 !important;
    }

    /* Кнопки «Проверить» и «Очистить» */
    [data-testid="stBaseButton-primary"],
    [data-testid="stBaseButton-secondary"] {
        min-height: 3.2rem !important;
        border-radius: 12px !important;
        transition: transform 0.15s ease, box-shadow 0.15s ease !important;
    }
    [data-testid="stBaseButton-primary"]:hover,
    [data-testid="stBaseButton-secondary"]:hover {
        transform: translateY(-1px) !important;
    }
    [data-testid="stBaseButton-primary"] p,
    [data-testid="stBaseButton-secondary"] p {
        font-size: 1.25rem !important;
        font-weight: 700 !important;
    }

    /* Обычный текст и пункты правил */
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li {
        font-size: 1.22rem !important;
        line-height: 1.65 !important;
    }

    /* Плашки уведомлений (Предупреждение / Успех) */
    [data-testid="stAlert"] p {
        font-size: 1.22rem !important;
        line-height: 1.55 !important;
    }

    /* Красивые скруглённые рамки контейнеров */
    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 16px !important;
        padding: 0.4rem !important;
    }

    /* Скрываем иконку якоря рядом с заголовком */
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

    st.markdown("### Результат")
    with st.container(border=True):
        if not st.session_state.checked:
            st.markdown("**Предупреждение!** —")
            st.markdown("**Осталось времени:** нажмите «Проверить» для расчёта.")
        else:
            d_date: date = st.session_state.deadline_date
            d_time: time = st.session_state.deadline_time
            selected_day: str = st.session_state.deadline_weekday
            actual_day: str = WEEKDAYS[d_date.weekday()]

            now_dt = get_now()
            deadline_dt = datetime.combine(d_date, d_time)
            diff_seconds = int((deadline_dt - now_dt).total_seconds())

            warnings = []
            if selected_day != actual_day:
                warnings.append(
                    f"Несостыковка дня недели: {d_date.strftime('%d.%m.%Y')} — это "
                    f"**{actual_day}**, а в поле указан(а) **{selected_day}**."
                )

            if st.session_state.check_time:
                if diff_seconds < 0:
                    warnings.append(
                        f"Срок сдачи уже прошёл (просрочено на **{format_duration(diff_seconds)}**)."
                    )
                    time_status = f"0 мин. (просрочено на {format_duration(diff_seconds)})"
                elif diff_seconds <= 3 * 3600:
                    warnings.append("Дедлайн совсем скоро (меньше 3 часов)!")
                    time_status = f"{format_duration(diff_seconds)} (Скоро!)"
                else:
                    time_status = format_duration(diff_seconds)
            else:
                time_status = "проверка времени отключена"

            if warnings:
                st.error("**Предупреждение!**\n\n" + "\n\n".join(f"• {w}" for w in warnings))
            else:
                st.success(f"Дата и день недели совпадают (**{actual_day}**). Ошибок не найдено.")

            st.markdown(f"**Осталось времени:** {time_status}")

# Правила работы (6 предложений из наброска)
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
