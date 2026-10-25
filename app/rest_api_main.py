import uvicorn

from app.settings import env_bound, settings

if __name__ == '__main__':
    uvicorn.run('app.fastapi.app:app', port=settings.PORT, reload=env_bound(False, True))
