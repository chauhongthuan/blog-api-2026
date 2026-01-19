from fastapi import FastAPI, Depends, HTTPException, File, UploadFile, Query, Header
from sqlalchemy.orm import Session
from pydantic import BaseModel
import database
import os, shutil

app = FastAPI()
database.init_db()

TOKEN = "Group5_Secret_2026"
UPLOAD_PATH = "uploads"
if not os.path.exists(UPLOAD_PATH):
    os.makedirs(UPLOAD_PATH)

class PostSchema(BaseModel):
    title: str
    content: str
    author: str

def get_db():
    db = database.SessionLocal()
    try: yield db
    finally: db.close()

@app.post("/login")
def login(user: str, passw: str):
    if user == "admin" and passw == "123":
        return {"token": TOKEN}
    raise HTTPException(status_code=401)

@app.get("/posts")
def get_posts(search: str = None, sort: str = "desc", db: Session = Depends(get_db)):
    query = db.query(database.Post)
    if search:
        query = query.filter(database.Post.title.contains(search))
    if sort == "asc":
        query = query.order_by(database.Post.created_at.asc())
    else:
        query = query.order_by(database.Post.created_at.desc())
    return query.all()

def verify_auth(authorization: str = Header(None)):
    if authorization != f"Bearer {TOKEN}":
        raise HTTPException(status_code=403)

@app.post("/posts", dependencies=[Depends(verify_auth)])
def add_post(item: PostSchema, db: Session = Depends(get_db)):
    db_post = database.Post(**item.dict())
    db.add(db_post)
    db.commit()
    return {"status": "success"}

@app.put("/posts/{id}", dependencies=[Depends(verify_auth)])
def edit_post(id: int, item: PostSchema, db: Session = Depends(get_db)):
    post = db.query(database.Post).filter(database.Post.id == id).first()
    if not post: raise HTTPException(404)
    post.title, post.content = item.title, item.content
    db.commit()
    return {"status": "updated"}

@app.delete("/posts/{id}", dependencies=[Depends(verify_auth)])
def delete_post(id: int, db: Session = Depends(get_db)):
    db.query(database.Post).filter(database.Post.id == id).delete()
    db.commit()
    return {"status": "deleted"}

@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    dest = os.path.join(UPLOAD_PATH, file.filename)
    with open(dest, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"url": dest}