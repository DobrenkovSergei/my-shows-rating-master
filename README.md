# My Shows Rating

## Запуск при помощи docker

Создать файл `.env` с содержимым:

``` bash
PROJECT_NAME=QAS-MSR
ENV=prod

PORT=8000
CORS_ORIGINS_STRING='http://127.0.0.1 http://127.0.0.1:3000'

POSTGRES_DB=my-shows-rating
POSTGRES_USER=postgres
POSTGRES_PASSWORD=123456
POSTGRES_HOST=msr-db
POSTGRES_PORT=5432
POSTGRES_PATH=${POSTGRES_DB}
POSTGRES_DSN=postgresql+asyncpg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@${POSTGRES_HOST}:${POSTGRES_PORT}/${POSTGRES_PATH}

HOST=0.0.0.0
FRONTEND_PORT=3000
ORIGIN=http://127.0.0.1
XFF_DEPTH=2
ADDRESS_HEADER=X-Forwarded-For
PROTOCOL_HEADER=X-Forwarded-Proto
HOST_HEADER=X-Forwarded-Host
SERVERDEV=false
```

Запустить docker compose

``` bash
docker compose up -d
```

Открыть приложение в [браузере (новая версия)](http://127.0.0.1) 🔥 

> Старая версия сайта доступна [здесь](http://127.0.0.1/old)


### Полезное

Для подключения к БД через DBeaver нужно указать

``` bash
POSTGRES_HOST=127.0.0.1
```

Для подключения к БД через терминал

``` bash
docker exec -it msr-db psql -U postgres -d my-shows-rating
```
