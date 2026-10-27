import os
from pathlib import Path

import allure
import psycopg
import pytest
from dotenv import load_dotenv

load_dotenv()

PROJECT_PATH = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_PATH / "data"

@pytest.fixture()
def db_connection():
    with allure.step("Подключаемся к базе данных"):
        with psycopg.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=os.getenv("DB_PORT", "5432"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
        ) as connection:
            yield connection

@pytest.fixture()
def prepare_series(db_connection, request):
    with db_connection.cursor() as cursor:
        try:
            with allure.step("Очищаем таблицу series перед тестом"):
                cursor.execute(
                    "TRUNCATE TABLE series RESTART IDENTITY CASCADE"
                )
                db_connection.commit()

            sql_file = DATA_PATH / request.param

            with allure.step(f"Читаем SQL-файл {request.param}"):
                sql_query = sql_file.read_text(encoding="utf-8")

            with allure.step("Добавляем тестовые данные в базу"):
                if sql_query.strip():
                    cursor.execute(sql_query)
                    db_connection.commit()

            with allure.step("Получаем количество сериалов в базе"):
                cursor.execute("SELECT COUNT(*) FROM series")
                series_count = cursor.fetchone()[0]

            # Запускаем тест
            yield series_count

        finally:
            with allure.step("Очищаем таблицу series после теста"):
                cursor.execute(
                    "TRUNCATE TABLE series RESTART IDENTITY CASCADE"
                )
                db_connection.commit()

@pytest.fixture()
def prepare_series_for_update(db_connection):
    with db_connection.cursor() as cursor:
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
            with allure.step("Получаем ID созданного сериала"):
                series_id = cursor.fetchone()[0]
            db_connection.commit()

    try:
        with allure.step(
                f"Передаём тесту ID сериала: {series_id}"
        ):
            yield series_id

    finally:
        with db_connection.cursor() as cursor:
            with allure.step(
                    f"Удаляем тестовый сериал с ID={series_id}"
            ):
                cursor.execute(
                    "DELETE FROM series WHERE id = %s",
                    (series_id,),
                )
                db_connection.commit()
