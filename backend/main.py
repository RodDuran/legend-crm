from fastapi import  FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Legend CRM 🚀"}

@app.get("/ping")
def ping():
    return {"status": "ok"}
