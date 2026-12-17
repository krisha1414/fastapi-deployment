from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI is running successfully!"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/about")
def about():
    return {"message": "My FastAPI deployment practical"}