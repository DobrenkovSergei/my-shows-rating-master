import os
from pathlib import Path

import allure
import psycopg
import pytest
from dotenv import load_dotenv

load_dotenv()

PROJECT_PATH = Path(__file__).resolve().parent.parent
SQL_FILE = PROJECT_PATH / "data" / "series.sql"


@pytest.fixture()
def prepare_series():

    with allure.step(
            "Подключаемся к базе данных и подготавливаем тестовые данные"):
        with psycopg.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=os.getenv("DB_PORT", "5432"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
        ) as connection:

            with connection.cursor() as cursor:
                try:
                    with allure.step("Очищаем таблицу series перед тестом"):
                        cursor.execute(
                            "TRUNCATE TABLE series RESTART IDENTITY CASCADE"
                        )

                    with allure.step("Читаем SQL-файл с тестовыми данными"):
                        sql_query = SQL_FILE.read_text(encoding="utf-8")

                    with allure.step("Добавляем тестовые данные в базу"):
                        cursor.execute(sql_query)
                        connection.commit()

                    # Запускаем тест
                    yield

                finally:
                    with allure.step("Очищаем таблицу series после теста"):
                        cursor.execute(
                            "TRUNCATE TABLE series RESTART IDENTITY CASCADE"
                        )
                        connection.commit()

@pytest.fixture()
def prepare_series_for_update():
    with psycopg.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=os.getenv("DB_PORT", "5432"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
    ) as connection:
        with connection.cursor() as cursor:

            with allure.step("Добавляем тестовые данные в базу"):
                cursor.execute(
                    """
                    INSERT INTO series (name, photo, rating, status, review)
                    VALUES (%s, %s, %s, %s, %s)
                    RETURNING id
                    """,
                    (
                        "Тестовый сериал",
                        "https://example.com/series.jpg",
                        5,
                        "watching",
                        "Исходный отзыв",
                    ),
                )

                series_id = cursor.fetchone()[0]
                connection.commit()

            yield series_id

            with allure.step("Удаляем тестовый сериал из базы"):
                cursor.execute(
                    "DELETE FROM series WHERE id = %s",
                    (series_id,),
                )
                connection.commit()

