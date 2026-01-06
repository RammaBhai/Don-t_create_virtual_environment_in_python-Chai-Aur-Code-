# main.py
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from datetime import datetime
import logging
import asyncio

app = FastAPI()

# =========================
# Logging configuration
# =========================
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


# =========================
# Home route
# =========================
@app.get("/")
async def home(request: Request):
    try:
        user_agent = request.headers.get("user-agent", "Unknown")
        response = {
            "message": "Hello, World!",
            "status": "success",
            "timestamp": datetime.utcnow().isoformat(),
            "user_agent": user_agent,
        }
        logging.info(f"Home route accessed. User-Agent: {user_agent}")
        return JSONResponse(content=response, status_code=200)
    except Exception as e:
        logging.error(f"Error in home route: {str(e)}")
        return JSONResponse(
            content={"message": "Internal Server Error", "error": str(e)},
            status_code=500,
        )


# =========================
# Async route
# =========================
@app.get("/async")
async def async_route():
    await asyncio.sleep(1)
    return {"message": "Hello from async route!"}


# =========================
# 404 error handler
# =========================
@app.exception_handler(404)
async def not_found(request: Request, exc):
    return JSONResponse(
        content={"error": "Page not found", "code": 404}, status_code=404
    )
