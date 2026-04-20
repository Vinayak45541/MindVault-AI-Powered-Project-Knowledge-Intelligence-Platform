from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.chat import router as chat_router
from app.api.modules import router as modules_router
from app.api.timeline import router as timeline_router
from app.api.dashboard import router as dashboard_router
from app.api.contributors import router as contributors_router
from app.api.decisions import router as decisions_router
from app.api.profile import router as profile_router


from app.db.database import engine
from app.db.models import Base



# Create tables
Base.metadata.create_all(bind=engine)



app = FastAPI(
    title="MindVault API"
)



# =========================
# CORS FIX (STRICT)
# =========================

origins = [

    "http://localhost:5173",
    "http://127.0.0.1:5173"

]

app.add_middleware(

    CORSMiddleware,

    allow_origins=origins,

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)



@app.get("/")
def root():

    return {
        "status": "MindVault Running"
    }



app.include_router(chat_router)
app.include_router(modules_router)
app.include_router(timeline_router)
app.include_router(dashboard_router)
app.include_router(contributors_router)
app.include_router(decisions_router)
app.include_router(profile_router)