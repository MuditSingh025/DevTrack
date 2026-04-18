from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from .. import db, models, schemas, auth

router = APIRouter(prefix="/activities", tags=["activities"])

@router.post("/github", response_model=schemas.GitHubActivity)
def add_github_activity(
    activity: schemas.GitHubActivityCreate,
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    db_activity = models.GitHubActivity(**activity.dict(), user_id=current_user.id)
    db.add(db_activity)
    db.commit()
    db.refresh(db_activity)
    return db_activity

@router.post("/leetcode", response_model=schemas.LeetCodeActivity)
def add_leetcode_activity(
    activity: schemas.LeetCodeActivityCreate,
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    db_activity = models.LeetCodeActivity(**activity.dict(), user_id=current_user.id)
    db.add(db_activity)
    db.commit()
    db.refresh(db_activity)
    return db_activity

@router.post("/codeforces", response_model=schemas.CodeforcesActivity)
def add_codeforces_activity(
    activity: schemas.CodeforcesActivityCreate,
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    db_activity = models.CodeforcesActivity(**activity.dict(), user_id=current_user.id)
    db.add(db_activity)
    db.commit()
    db.refresh(db_activity)
    return db_activity

@router.get("/github", response_model=List[schemas.GitHubActivity])
def get_github_activities(
    start_date: Optional[datetime] = Query(None),
    end_date: Optional[datetime] = Query(None),
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    query = db.query(models.GitHubActivity).filter(models.GitHubActivity.user_id == current_user.id)
    if start_date:
        query = query.filter(models.GitHubActivity.date >= start_date)
    if end_date:
        query = query.filter(models.GitHubActivity.date <= end_date)
    return query.all()

@router.get("/leetcode", response_model=List[schemas.LeetCodeActivity])
def get_leetcode_activities(
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    return db.query(models.LeetCodeActivity).filter(models.LeetCodeActivity.user_id == current_user.id).all()

@router.get("/codeforces", response_model=List[schemas.CodeforcesActivity])
def get_codeforces_activities(
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    return db.query(models.CodeforcesActivity).filter(models.CodeforcesActivity.user_id == current_user.id).all()