set dotenv-load

run:
    PYTHONPATH=:./app python app/rest_api_main.py

test *ARGS:
    python -m pytest {{ARGS}}

[no-cd]
gen-api-client:
    bun x openapi-typescript http://127.0.0.1:$PORT/api/openapi.json --output ./src/lib/api_client/v1.d.ts --default-non-nullable
    bun x prettier ./src/lib/api_client/v1.d.ts --write
