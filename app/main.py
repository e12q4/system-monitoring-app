from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import users
from app.routers import auth       # <-- ДОБАВЛЕНО
from app.routers import rooms      # <-- ДОБАВЛЕНО

from app.routers import tickets  # <-- ДОБАВЛЕНО

app = FastAPI(
    title="Academy Support API",
    description="Backend service for academy support system",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключение маршрутов
app.include_router(users.router)
app.include_router(auth.router)      # <-- ДОБАВЛЕНО
app.include_router(rooms.router)     # <-- ДОБАВЛЕНО

app.include_router(tickets.router)  # <-- ДОБАВЛЕНО

@app.get("/")
async def root():
    return {"message": "Academy Support API is running", "docs": "/docs"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}