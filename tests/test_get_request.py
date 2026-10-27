import requests
import allure
import pytest
import psycopg
import os
from jsonschema import validate

from helpers.file_helpers import load_yaml

from config.api_config import BASE_URL

@pytest.mark.parametrize(
    "prepare_series",
    ["series_0.sql", "series_1.sql", "series_3.sql"],
    indirect=True,
    ids=["zero-series", "one-series", "three-series"]
    )

@allure.suite("Тесты сериалов")
@allure.feature("Получение списка сериалов")
@allure.title("Получение списка сериалов")
def test_get_series(prepare_series):
    expected_count = prepare_series

    with allure.step("Отправляем GET-запрос на получение сериалов"):
        response = requests.get(
            BASE_URL + "/series"
        )

    with allure.step("Проверяем статус-код ответа"):
        assert response.status_code == 200, (
            f"Ошибка получения списка сериалов: {response.text}"
        )

    with allure.step("Проверяем количество сериалов в ответе"):
        body = response.json()
        assert len(body) == expected_count

    with allure.step("Загрузка YAML-схемы"):
        template = load_yaml("series_get.yml")
    with allure.step("Проверяем JSON-ответ по YAML-схеме"):
        validate(instance=body, schema=template)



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
@allure.feature("Обновление сериалов")
@allure.title("Изменение поля сериала: {field}")
def test_update_series_field(prepare_series_for_update, field, new_value):
    series_id = prepare_series_for_update

    with allure.step("Подготавливаем исходные данные сериала"):
        payload = {
            "name": "Тестовый сериал",
            "photo": "https://example.com/series.jpg",
            "rating": 5,
            "status": "watching",
            "review": "Исходный отзыв",
        }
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
                with allure.step(
                        f"Получаем из БД сериал с id={series_id}"
                ):
                    cursor.execute(
                        """
                        SELECT name, photo, rating, status, review
                        FROM series
                        WHERE id = %s
                        """,
                        (series_id,),
                    )
                    row = cursor.fetchone()

                with allure.step("Проверяем наличие сериала в БД"):
                    assert row is not None, (
                        f"Сериал с id={series_id} не найден в базе"
                    )

                with allure.step(
                        f"Проверяем обновление поля {field} в БД"
                ):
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
