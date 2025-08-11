from fastapi  import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Workout  AI backend is running"}