from fastapi import FastAPI
from database import engine, Base
from routers.evaluation import router as evaluate_router
from routers.history import router as history_router
from routers.dashboard import router as dashboard_router
from fastapi.middleware.cors import CORSMiddleware
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI Answer Evaluation System")

# Create tables if they don't exist
try:
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created successfully")
except Exception as e:
    logger.warning(f"Database tables may already exist: {e}")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(evaluate_router)
app.include_router(history_router)
app.include_router(dashboard_router)


@app.get("/")
def home():
    return {"message": "AI Evaluation Backend Running"}
