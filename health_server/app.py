
from fastapi import FastAPI

from database import initialize_database
from routes import router

app = FastAPI(
    title="Health Ministry Server",
    version="1.0.0"
)

# ==========================================
# Register Routes
# ==========================================

app.include_router(router)


# ==========================================
# Startup
# ==========================================

@app.on_event("startup")
def startup():

    initialize_database()

    print("✅ Health Server Started")


# ==========================================
# Home
# ==========================================

@app.get("/")
def home():

    return {

        "ministry": "Ministry of Health",

        "status": "Running"

    }
