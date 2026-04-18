from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from .. import models

def update_streak(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    
    # Check if user has activity today
    today = datetime.utcnow().date()
    
    github_today = db.query(models.GitHubActivity).filter(
        models.GitHubActivity.user_id == user_id,
        models.GitHubActivity.date >= today,
        models.GitHubActivity.date < today + timedelta(days=1)
    ).first()
    
    leetcode_today = db.query(models.LeetCodeActivity).filter(
        models.LeetCodeActivity.user_id == user_id,
        models.LeetCodeActivity.solved_at >= today,
        models.LeetCodeActivity.solved_at < today + timedelta(days=1)
    ).first()
    
    codeforces_today = db.query(models.CodeforcesActivity).filter(
        models.CodeforcesActivity.user_id == user_id,
        models.CodeforcesActivity.date >= today,
        models.CodeforcesActivity.date < today + timedelta(days=1)
    ).first()
    
    has_activity_today = github_today or leetcode_today or codeforces_today
    
    if has_activity_today:
        if user.streak_start is None:
            user.streak_start = datetime.utcnow()
            user.current_streak = 1
        else:
            # Check if streak is consecutive
            last_activity_date = max(
                (github_today.date if github_today else datetime.min),
                (leetcode_today.solved_at if leetcode_today else datetime.min),
                (codeforces_today.date if codeforces_today else datetime.min)
            )
            
            if last_activity_date.date() == today:
                user.current_streak += 1
            else:
                user.current_streak = 1
                user.streak_start = datetime.utcnow()
        
        if user.current_streak > user.longest_streak:
            user.longest_streak = user.current_streak
    else:
        # Reset streak if no activity today
        user.current_streak = 0
        user.streak_start = None
    
    db.commit()

def check_streak_notifications(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    
    # Check for milestone streaks
    milestones = [7, 14, 30, 50, 100]
    if user.current_streak in milestones:
        notification = models.Notification(
            user_id=user_id,
            type="streak",
            message=f"Congratulations! You've reached a {user.current_streak}-day streak!"
        )
        db.add(notification)
        db.commit()
    
    # Check for streak break
    if user.current_streak == 0 and user.longest_streak > 0:
        notification = models.Notification(
            user_id=user_id,
            type="streak",
            message="Your streak has been reset. Keep coding to build it back up!"
        )
        db.add(notification)
        db.commit()