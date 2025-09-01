from fastapi import FastAPI
import uvicorn
from database import create_tables
from route import user_route, wallet_route, transaction_route, transfer_route
app = FastAPI()
@app.on_event("startup")
def startup_event():
    create_tables()
@app.get("/")
def test():
    return {"message": "hello world"}
app.include_router(user_route.router)
app.include_router(wallet_route.router)
app.include_router(transaction_route.router)
app.include_router(transfer_route.router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", reload=True, port=9888)
