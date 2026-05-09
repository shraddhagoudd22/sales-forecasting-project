from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():

    return {
        "message": "Sales Forecasting API is running"
    }

@app.get("/forecast")
def forecast():

    return {
        "model": "SARIMA",
        "forecast": "Sales forecast generated successfully"
    }