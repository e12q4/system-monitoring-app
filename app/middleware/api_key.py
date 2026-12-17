from fastapi import Request, HTTPException, status
from app.config import get_settings

settings = get_settings()

async def require_internal_api_key(request: Request):
    """Проверка внутреннего API-ключа для запросов от ботов"""
    api_key = request.headers.get("X-Internal-Api-Key")
    if not api_key or api_key != settings.INTERNAL_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"success": False, "error": {"code": "INVALID_API_KEY", "message": "Неверный или отсутствующий X-Internal-Api-Key"}}
        )
    return True