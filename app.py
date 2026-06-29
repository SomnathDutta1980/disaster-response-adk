from fastapi import FastAPI
from config import settings
app=FastAPI(title=settings.APP_NAME)
@app.get("/")
def root():
    return {"application":settings.APP_NAME}
@app.get("/health")
def health():
    return {"status":"healthy"}
