"""Blog router with async SQLAlchemy integration."""

from datetime import datetime
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database.session import get_db
from ..models.blog import BlogPost
from ..schemas.blog import BlogCreate, BlogRead

router = APIRouter(prefix="/api/v1", tags=["blogs"])


@router.post("/blogs", response_model=BlogRead, status_code=status.HTTP_201_CREATED)
def create_blog(blog_in: BlogCreate, db: Session = Depends(get_db)):
    payload = blog_in.model_dump()
    if payload.get("published"):
        payload["published_at"] = datetime.utcnow()
    new_post = BlogPost(**payload)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.get("/blogs", response_model=List[BlogRead])
def list_blogs(db: Session = Depends(get_db)):
    posts = db.query(BlogPost).order_by(BlogPost.created_at.desc()).all()
    return posts


@router.get("/blogs/{post_id}", response_model=BlogRead)
def get_blog(post_id: int, db: Session = Depends(get_db)):
    post = db.query(BlogPost).filter(BlogPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    return post


@router.put("/blogs/{post_id}", response_model=BlogRead)
def update_blog(post_id: int, blog_in: BlogCreate, db: Session = Depends(get_db)):
    post = db.query(BlogPost).filter(BlogPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    payload = blog_in.model_dump()
    if payload.get("published") and not post.published_at:
        payload["published_at"] = datetime.utcnow()
    for field, value in payload.items():
        setattr(post, field, value)
    db.commit()
    db.refresh(post)
    return post


@router.delete("/blogs/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog(post_id: int, db: Session = Depends(get_db)):
    post = db.query(BlogPost).filter(BlogPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    db.delete(post)
    db.commit()
    return None
