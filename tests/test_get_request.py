import requests
import allure

from config.api_config import BASE_URL

@allure.suite("Тесты сериалов")
@allure.title("Получение списка сериалов")
def test_get_series(prepare_series):

    with allure.step("Отправляем GET-запрос на получение сериалов"):
        response = requests.get(
            f"{BASE_URL}/series",
            timeout=10,
        )

    with allure.step("Проверяем статус-код ответа"):
        assert response.status_code == 200, (
            f"Ошибка получения списка сериалов: {response.text}"
        )

    with allure.step("Получаем список сериалов из ответа"):
        series = response.json()
        assert series, "Список сериалов пуст"

    with allure.step("Проверяем наличие тестовых сериалов"):
        response_text = str(series)

        assert "Breakind Bad" in response_text, (
        "Сериал Breaking Bad не найден в ответе"
        )
        assert "Серьёзный человек" in response_text, (
        "Сериал «Серьёзный человек» не найден в ответе"
        )
        assert "Трудности ассимиляции" in response_text, (
        "Сериал «Трудности ассимиляции» не найден в ответе"
        )