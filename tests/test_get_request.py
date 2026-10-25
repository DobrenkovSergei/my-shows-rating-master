import requests
import allure
import pytest
import psycopg
import os

from config.api_config import BASE_URL

@allure.suite("Тесты сериалов")
@allure.title("Получение списка сериалов")
def test_get_series(prepare_series):

    with allure.step("Отправляем GET-запрос на получение сериалов"):
        response = requests.get(
            BASE_URL + "/series"
        )

    with allure.step("Проверяем статус-код ответа"):
        assert response.status_code == 200, (
            f"Ошибка получения списка сериалов: {response.text}"
        )

    with allure.step("Получаем список сериалов из ответа"):
        series = response.json()
        assert series, "Список сериалов пуст"

    with allure.step("Проверяем наличие тестовых сериалов"):
        names = [item["name"] for item in series]

        assert "Breakind Bad" in names, (
        "Сериал Breaking Bad не найден в ответе"
        )
        assert "Серьёзный человек" in names, (
        "Сериал «Серьёзный человек» не найден в ответе"
        )
        assert "Трудности ассимиляции" in names, (
        "Сериал «Трудности ассимиляции» не найден в ответе"
        )


@pytest.mark.parametrize(
    "field, new_value",
    [
        ("name", "Обновлённое название"),
        ("photo", "https://example.com/new-photo.jpg"),
        ("rating", 9),
        ("status", "watched"),
        ("review", "Обновлённый отзыв"),
    ],
    ids=[
        "update-name",
        "update-photo",
        "update-rating",
        "update-status",
        "update-review",
    ],
)
@allure.suite("Тесты сериалов")
@allure.title("Изменение поля сериала: {field}")
def test_update_series_field(prepare_series_for_update, field, new_value):
    series_id = prepare_series_for_update

    # Исходные данные тестового сериала
    payload = {
        "name": "Тестовый сериал",
        "photo": "https://example.com/series.jpg",
        "rating": 5,
        "status": "watching",
        "review": "Исходный отзыв",
    }
    # Меняем только одно поле в текущем тест-кейсе
    payload[field] = new_value

    with allure.step(f"Отправляем PUT-запрос, изменяя поле {field}"):
        response = requests.put(
            f"{BASE_URL}/series/{series_id}",
            json= payload
        )

    with allure.step("Проверяем статус-код ответа"):
        assert response.status_code == 200, (
            f"Не удалось обновить поле {field}. "
            f"Статус: {response.status_code}. "
            f"Ответ: {response.text}"
        )

    with allure.step(f"Проверяем изменение поля {field} в базе данных"):
        with psycopg.connect(
                host=os.getenv("DB_HOST", "localhost"),
                port=os.getenv("DB_PORT", "5432"),
                dbname=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
        ) as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT name, photo, rating, status, review
                    FROM series
                    WHERE id = %s
                    """,
                    (series_id,),
                )

                row = cursor.fetchone()

                assert row is not None, (
                    f"Сериал с id={series_id} не найден в базе"
                )

                actual_values = {
                    "name": row[0],
                    "photo": row[1],
                    "rating": row[2],
                    "status": row[3],
                    "review": row[4],
                }

                assert actual_values[field] == new_value, (
                    f"Поле {field} не обновилось. "
                    f"Ожидалось: {new_value!r}, "
                    f"получено: {actual_values[field]!r}"
                )
