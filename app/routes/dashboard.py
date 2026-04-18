from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import db, models, schemas, auth
from ..services import analytics, streak

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/analytics", response_model=schemas.AnalyticsResponse)
def get_analytics(
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    return analytics.get_user_analytics(db, current_user.id)

@router.get("/leaderboard", response_model=schemas.LeaderboardResponse)
def get_leaderboard(
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    return analytics.get_leaderboard(db, current_user.id)

@router.get("/streak")
def get_streak_info(
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    return {
        "current_streak": current_user.current_streak,
        "longest_streak": current_user.longest_streak,
        "streak_start": current_user.streak_start
    }