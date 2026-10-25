FROM python:3.12.2-slim
# Использование образа системы с Python 3.12.2 уменьшенной версии slim.

ENV \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONFAULTHANDLER=1 \
    PYTHONHASHSEED=random \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    PIP_DEFAULT_TIMEOUT=100 \
    POETRY_VERSION=1.7.1
# Установка переменных окружения для работы python и установки зависимостей.

RUN pip install "poetry==$POETRY_VERSION"
# Установка менеджера зависимостей Poetry. Версия берется из переменной окружения.

COPY poetry.lock pyproject.toml /app/
# Копирование файлов зависимостей Poetry в директорию /app в контейнере.

WORKDIR /app
# Установка /app как рабочей директории для команд Dockerfile, которые следуют далее.

RUN poetry config virtualenvs.create false
# Настройка Poetry, чтобы устанавливать пакеты непосредственно в контейнер.

RUN poetry install --without dev --without test --no-root --no-interaction --no-ansi
# Установка зависимостей с помощью Poetry, исключая зависимости для разработки и тестирования.

COPY . /app/
# Копирование всей текущей директории в /app в контейнере.

RUN chmod +x start.sh
# Делаем скрипт start.sh исполняемым.

CMD ["./start.sh"]
# Установка команды для выполнения скрипта start.sh при запуске контейнера.
