from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
import models, schemas, auth
from database import engine, get_db
from fastapi.security import OAuth2PasswordRequestForm

# Buat tabel di database jika belum ada
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="LifeSync API")

# --- AUTHENTICATION ---
@app.post("/register", response_model=schemas.User, status_code=status.HTTP_201_CREATED)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username sudah terdaftar")
    
    new_user = models.User(username=user.username, password=user.password) # Harusnya di-hash, tapi untuk UTS ini cukup
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    if not user or user.password != form_data.password:
        raise HTTPException(status_code=401, detail="Username atau password salah")
    
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

# --- CRUD RESOURCES ---

# 1. CREATE (Tambah Barang)
@app.post("/resources", response_model=schemas.Resource, status_code=status.HTTP_201_CREATED)
def create_resource(resource: schemas.ResourceCreate, db: Session = Depends(get_db), token: str = Depends(auth.oauth2_scheme)):
    new_res = models.Resource(**resource.dict())
    db.add(new_res)
    db.commit()
    db.refresh(new_res)
    return new_res

# 2. READ (Lihat Semua Barang)
@app.get("/resources", response_model=list[schemas.Resource])
def read_resources(db: Session = Depends(get_db)):
    return db.query(models.Resource).all()

# 3. UPDATE (Edit Stok Barang)
@app.put("/resources/{resource_id}")
def update_resource(resource_id: int, updated_data: schemas.ResourceCreate, db: Session = Depends(get_db), token: str = Depends(auth.oauth2_scheme)):
    db_res = db.query(models.Resource).filter(models.Resource.id == resource_id).first()
    if not db_res:
        raise HTTPException(status_code=404, detail="Barang tidak ditemukan")
    
    db_res.name = updated_data.name
    db_res.category = updated_data.category
    db_res.stock = updated_data.stock
    db_res.location = updated_data.location
    
    db.commit()
    return {"message": "Data berhasil diperbarui"}

# 4. DELETE (Hapus Barang)
@app.delete("/resources/{resource_id}")
def delete_resource(resource_id: int, db: Session = Depends(get_db), token: str = Depends(auth.oauth2_scheme)):
    db_res = db.query(models.Resource).filter(models.Resource.id == resource_id).first()
    if not db_res:
        raise HTTPException(status_code=404, detail="Barang tidak ditemukan")
    
    db.delete(db_res)
    db.commit()
    return {"message": "Barang berhasil dihapus"}