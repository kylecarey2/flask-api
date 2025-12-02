# pip install fastapi[standard]
# start using fastapi dev server.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI()

# Models
class Item(BaseModel):
    name: str
    price: float

# can be empty fields with the update models
class ItemUpdate(BaseModel):
    name: str | None = None
    price: float | None = None

class User(BaseModel):
    username: str
    email: str

class UserUpdate(BaseModel):
    username: str | None = None
    email: str | None = None

# Store data in dictionary of id: Item/User
items: Dict[int, dict] = {}
users: Dict[int, dict] = {}

# Root endpoint
@app.get("/")
def get_root():
    return "Hello World!"

# Items endpoints
@app.get("/items")
def get_all_items():
    return items

@app.post("/items")
def create_item(item: Item):
    item_id = len(items) + 1
    items[item_id] = item.dict()
    return {"id": item_id, **items[item_id]}

@app.put("/items/{item_id}")
def fully_update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    items[item_id] = item.dict()
    return items[item_id]

@app.patch("/items/{item_id}")
def partially_update_item(item_id: int, update: ItemUpdate):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    stored = items[item_id]
    new_data = update.dict(exclude_unset=True)
    stored.update(new_data)
    return stored

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    del items[item_id]
    return {"status": "deleted"}

# User endpoints
@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    return users[user_id]

@app.post("/users")
def create_user(user: User):
    user_id = len(users) + 1
    users[user_id] = user.dict()
    return {"id": user_id, **users[user_id]}

@app.put("/users/{user_id}")
def fully_update_user(user_id: int, user: User):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    users[user_id] = user.dict()
    return users[user_id]

@app.patch("/users/{user_id}")
def partially_update_user(user_id: int, update: UserUpdate):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    stored = users[user_id]
    new_data = update.dict(exclude_unset=True)
    stored.update(new_data)
    return stored

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    del users[user_id]
    return {"status": "deleted"}
