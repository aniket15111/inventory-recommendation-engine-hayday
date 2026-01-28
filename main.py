from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from logic import calculate_storage_limits

app = FastAPI()

# Allow frontend access (important!)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # restrict later
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/calculate")
def calculate(level: int, barn_size: int):
    try:
        return calculate_storage_limits(level, barn_size)
    except Exception as e:
        return {"error": str(e)}
