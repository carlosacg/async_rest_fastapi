from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi_cache import FastAPICache
from fastapi_cache.backends.inmemory import InMemoryBackend

from routes.weather import router as weather_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    FastAPICache.init(InMemoryBackend(), prefix="weather-cache")
    yield


app = FastAPI(lifespan=lifespan)

# Register routes
app.include_router(weather_router, prefix="/weather", tags=["Weather"])
