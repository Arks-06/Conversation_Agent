from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from app.routes import router as chat_router

app = FastAPI(title="Audio Bot Pipeline")

# middleware tells the backend to accept those connections.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for local testing
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)


# connects the core engine from app/routes.py to the main server
app.include_router(chat_router)

# A simple HTTP GET route to verify the server is alive before testing the WebSocket
@app.get("/")
async def root():
    return {"status": "online", "message": "The Audio Bot Backend is listening."}

# allows running the file directly via `python main.py`
# if __name__ == "__main__":
#     uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)