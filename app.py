from datetime import date, datetime, time, timedelta, timezone
import streamlit as st

st.set_page_config(
    page_title="Проверка студенческих дедлайнов",
    page_icon="📅",
    layout="centered",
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

# Локальный часовой пояс (UTC+5, Казахстан) для корректной работы и локально, и в облаке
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
st.caption("Локальный помощник для защиты от путаницы в датах и днях недели")

# Основная форма в рамке (по наброску)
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

    col_check, col_clear = st.columns(2)
    with col_check:
        if st.button("Проверить", type="primary", use_container_width=True):
            st.session_state.checked = True
    with col_clear:
        st.button("Очистить", on_click=clear_form, use_container_width=True)

    st.markdown("**Результат**")
    with st.container(border=True):
        if not st.session_state.checked:
            st.write("Предупреждение! —")
            st.write("Осталось времени: нажмите «Проверить» для расчёта.")
        else:
            d_date: date = st.session_state.deadline_date
            d_time: time = st.session_state.deadline_time
            selected_day: str = st.session_state.deadline_weekday
            actual_day: str = WEEKDAYS[d_date.weekday()]

            # Определяем текущее время (реальное или из блока ручного теста)
            if st.session_state.get("use_custom_now", False):
                now_dt = datetime.combine(
                    st.session_state.custom_now_date,
                    st.session_state.custom_now_time,
                )
            else:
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

            st.write(f"**Осталось времени:** {time_status}")
            st.caption(
                f"Текущее время для расчёта: {now_dt.strftime('%d.%m.%Y %H:%M')} "
                f"({WEEKDAYS[now_dt.weekday()]})"
            )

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

# Дополнительный блок для проверки 3 тестовых сценариев из рукописных заметок
with st.expander("Ручной расчёт (проверка 3 тестов из тетради)"):
    st.checkbox(
        "Использовать заданное «Сегодня» вместо системных часов",
        key="use_custom_now",
    )
    c1, c2 = st.columns(2)
    with c1:
        st.date_input(
            "Текущая дата (Сегодня)",
            value=date(2026, 11, 27),
            format="DD.MM.YYYY",
            key="custom_now_date",
        )
    with c2:
        st.time_input(
            "Текущее время",
            value=time(14, 0),
            step=60,
            key="custom_now_time",
        )
