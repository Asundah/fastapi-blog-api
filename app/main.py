from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas, database

# Create the database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title = "Blog API",
    description = "Blog API with SQLite database"
)

# CREATE - New post
@app.post("/posts/", response_model=schemas.PostResponse)
def create_post(post: schemas.PostCreate, db: Session = Depends(database.get_db)):
    db_post = models.Post(**post.dict())
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

# READ ALL - Get all posts
@app.get("/posts/", response_model=List[schemas.PostResponse])
def get_posts(
    db: Session = Depends(database.get_db),
    skip: int = 0,
    limit: int = 100
):
    return db.query(models.Post).offset(skip).limit(limit).all()

# READ ONE - Get a single post by ID
@app.get("/posts/{post_id}", response_model=schemas.PostResponse)
def get_post(post_id: int, db: Session = Depends(database.get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

# UPDATE - Update a post by ID
@app.put("/posts/{post_id}", response_model=schemas.PostResponse)
def update_post(
    post_id: int,
    post_update: schemas.PostUpdate,
    db: Session = Depends(database.get_db)
):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, deatil="Post not found")
    
    # Update only fields that were provided
    update_data = post_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(post, key, value)

    db.commit()
    db.refresh(post)
    return post

# DELETE - Delete a post by ID
@app.delete("/posts/{post_id}")
def delete_post(post_id: int, db: Session = Depends(database.get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    db.delete(post)
    db.commit() 
    return {"message": "Post deleted successfully"}

# ROOT
@app.get("/")
def root():
    return {"message": "Welcome to the Blog API! Visit /docs for API documentation."}