from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Global variables to store account balances
account_balance: int = 75000
recipient_balance: int = 0

class User(BaseModel):
    name: str
    pin_number: int

class Transfer(BaseModel):
    recipient_name: str
    amount_to_transfer: int

@app.post("/authenticate")
async def authenticate(user: User):
    return {"message": f"Authentication successful for {user.name}", "account_balance": account_balance}

@app.post("/bank_transfer")
async def bank_transfer(transfer: Transfer):
    global account_balance, recipient_balance
    if transfer.amount_to_transfer > account_balance:
        raise HTTPException(status_code=400, detail="Insufficient funds")
    
    account_balance -= transfer.amount_to_transfer
    recipient_balance += transfer.amount_to_transfer
    
    return {
        "message": f"Successfully transferred {transfer.amount_to_transfer} to {transfer.recipient_name}",
        "your_updated_balance": account_balance,
        "recipient_updated_balance": recipient_balance
    }
