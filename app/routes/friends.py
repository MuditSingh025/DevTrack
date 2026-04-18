from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import db, models, schemas, auth

router = APIRouter(prefix="/friends", tags=["friends"])

@router.post("/request", response_model=schemas.Friend)
def send_friend_request(
    friend: schemas.FriendCreate,
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    # Check if friend exists
    friend_user = db.query(models.User).filter(models.User.id == friend.friend_id).first()
    if not friend_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check if request already exists
    existing = db.query(models.Friend).filter(
        models.Friend.user_id == current_user.id,
        models.Friend.friend_id == friend.friend_id
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Friend request already exists")
    
    db_friend = models.Friend(user_id=current_user.id, friend_id=friend.friend_id)
    db.add(db_friend)
    db.commit()
    db.refresh(db_friend)
    return db_friend

@router.post("/accept/{friend_id}")
def accept_friend_request(
    friend_id: int,
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    friend_request = db.query(models.Friend).filter(
        models.Friend.user_id == friend_id,
        models.Friend.friend_id == current_user.id,
        models.Friend.status == "pending"
    ).first()
    
    if not friend_request:
        raise HTTPException(status_code=404, detail="Friend request not found")
    
    friend_request.status = "accepted"
    db.commit()
    return {"message": "Friend request accepted"}

@router.get("/", response_model=List[schemas.Friend])
def get_friends(
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    return db.query(models.Friend).filter(
        models.Friend.user_id == current_user.id
    ).all()