import time
from google import genai


def analyze_room(
    api_key,
    length,
    width,
    windows,
    doors,
    people,
    zones,
    wishes
):
    client = genai.Client(api_key=api_key)

    area = length * width

    prompt = f"""
Ты профессиональный архитектор и помощник по планировке помещений.

Проанализируй помещение:

Длина: {length} м
Ширина: {width} м
Площадь: {area:.2f} м²
Количество окон: {windows}
Количество дверей: {doors}
Количество жильцов: {people}
Функциональные зоны: {", ".join(zones)}
Пожелания пользователя: {wishes}

Предложи:

1. Функциональное зонирование.
2. Размещение мебели.
3. Преимущества планировки.
4. Возможные недостатки.
5. Рекомендации по улучшению.

Учитывай удобство передвижения,
естественное освещение и рациональное
использование площади.

Не придумывай точное расположение окон
и дверей, если пользователь его не указал.

Отвечай на русском языке.
"""

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt
            )

            return response.text

        except Exception as e:
            if "503" in str(e) and attempt < 2:
                time.sleep(2 ** (attempt + 1))
            else:
                raise
            
