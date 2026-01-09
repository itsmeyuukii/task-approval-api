from fastapi import FastAPI

app = FastAPI(title="Task & Approval Tracker API")


@app.get("/")
def root():
    return {"message": "API is running 🚀"}
