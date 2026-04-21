from pydantic import BaseModel

# --- Skema untuk User ---
class UserCreate(BaseModel):
    username: str
    password: str

class User(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True
        orm_mode = True

# --- Skema untuk Barang (Resource) ---
class ResourceCreate(BaseModel):
    name: str
    category: str
    stock: int
    location: str

class Resource(BaseModel):
    id: int
    name: str
    category: str
    stock: int
    location: str

    class Config:
        from_attributes = True
        orm_mode = True