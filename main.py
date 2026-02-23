from fastapi import FastAPI
from routes.dashboard import router as dashboard_router
from routes.upload import router as upload_router   # 👈 ADD THIS

app = FastAPI()

app.include_router(dashboard_router, prefix="/api")
app.include_router(upload_router, prefix="/api")    # 👈 ADD THIS

@app.on_event("startup")
async def startup_event():
    print("\n🚀 Server Started!")
    print("👉 Dashboard: http://127.0.0.1:8000/api/dashboard")
    print("👉 Upload API: http://127.0.0.1:8000/api/upload\n")