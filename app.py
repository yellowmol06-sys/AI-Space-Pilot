import streamlit as st
from ai_analysis import analyze_room
from floor_plan import create_floor_plan


# Настройки страницы
st.set_page_config(
    page_title="AI Space Pilot",
    page_icon="🏠",
    layout="wide"
)

# Заголовок
st.title("🏠 AI Space Pilot")
st.subheader("Интеллектуальный помощник архитектора")

st.write(
    "Создайте планировку помещения с помощью "
    "искусственного интеллекта."
)

st.divider()


# 1. Размеры помещения
st.header("📐 1. Параметры помещения")

col1, col2 = st.columns(2)

with col1:
    length = st.number_input(
        "Длина помещения (м)",
        min_value=1.0,
        max_value=100.0,
        value=6.0,
        step=0.5
    )

with col2:
    width = st.number_input(
        "Ширина помещения (м)",
        min_value=1.0,
        max_value=100.0,
        value=5.0,
        step=0.5
    )

area = length * width

st.info(f"Площадь помещения: {area:.2f} м²")

st.divider()


# 2. Окна и двери
st.header("🚪 2. Окна и дверные проёмы")

col3, col4 = st.columns(2)

with col3:
    windows = st.number_input(
        "Количество окон",
        min_value=0,
        max_value=20,
        value=1
    )

with col4:
    doors = st.number_input(
        "Количество дверей",
        min_value=1,
        max_value=20,
        value=1
    )

st.divider()


# 3. Пользователи помещения
st.header("👥 3. Информация о жильцах")

people = st.number_input(
    "Количество жильцов",
    min_value=1,
    max_value=20,
    value=2
)

st.divider()


# 4. Функциональные зоны
st.header("🛋️ 4. Желаемые функциональные зоны")

zones = st.multiselect(
    "Выберите необходимые помещения:",
    [
        "Спальня",
        "Гостиная",
        "Кухня",
        "Санузел",
        "Рабочее место",
        "Гардеробная",
        "Зона хранения",
        "Детская"
    ],
    default=[
        "Спальня",
        "Гостиная",
        "Кухня",
        "Санузел"
    ]
)

st.divider()


# 5. Дополнительные пожелания
st.header("💬 5. Дополнительные пожелания")

wishes = st.text_area(
    "Опишите ваши пожелания к планировке:",
    placeholder=(
        "Например: хочу просторную гостиную, "
        "больше естественного освещения и "
        "отдельное рабочее место..."
    )
)

st.divider()


# 6. Визуализация
st.divider()

st.header("📐 6. Визуализация помещения")

if st.button("🏠 Построить 2D-план", use_container_width=True):

    if not zones:
        st.warning("Выберите функциональные зоны.")

    else:
        fig = create_floor_plan(
            length,
            width,
            zones,
            windows,
            doors
        )

        st.success("2D-план успешно создан!")

        st.pyplot(fig)

        st.caption(
            "Схематичная визуализация AI Space Pilot. "
            "Расположение мебели условное."
        )

st.divider()


# 7. Анализ Gemini
st.header("🤖 7. Анализ искусственного интеллекта")

if st.button(
    "✨ Создать планировку с помощью ИИ",
    type="primary",
    use_container_width=True
):

    if not zones:
        st.warning(
            "Выберите хотя бы одну функциональную зону."
        )

    else:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]

            with st.spinner(
                "Gemini анализирует ваше помещение..."
            ):

                result = analyze_room(
                    api_key=api_key,
                    length=length,
                    width=width,
                    windows=windows,
                    doors=doors,
                    people=people,
                    zones=zones,
                    wishes=wishes
                )

            st.success(
                "Анализ помещения завершён!"
            )

            st.subheader(
                "Рекомендации AI Space Pilot"
            )

            st.markdown(result)

        except KeyError:
            st.error(
                "API-ключ не найден. "
                "Проверьте файл .streamlit/secrets.toml."
            )

        except Exception as e:
            st.error(
                f"Ошибка при обращении к Gemini: {e}"
            )