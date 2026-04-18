from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from .. import db, models, schemas, auth
import openai
import os

router = APIRouter(prefix="/insights", tags=["ai-insights"])

openai.api_key = os.getenv("OPENAI_API_KEY")

@router.get("/", response_model=List[schemas.AIInsight])
def get_insights(
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    return db.query(models.AIInsight).filter(
        models.AIInsight.user_id == current_user.id
    ).order_by(models.AIInsight.generated_at.desc()).all()

@router.post("/generate")
def generate_insight(
    background_tasks: BackgroundTasks,
    db: Session = Depends(db.get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    background_tasks.add_task(generate_ai_insight, db, current_user.id)
    return {"message": "AI insight generation started"}

def generate_ai_insight(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    
    # Gather user data for insight generation
    leetcode_count = db.query(models.LeetCodeActivity).filter(
        models.LeetCodeActivity.user_id == user_id
    ).count()
    
    github_commits = db.query(models.GitHubActivity).filter(
        models.GitHubActivity.user_id == user_id
    ).count()
    
    codeforces_contests = db.query(models.CodeforcesActivity).filter(
        models.CodeforcesActivity.user_id == user_id
    ).count()
    
    prompt = f"""
    Based on this developer's activity:
    - LeetCode problems solved: {leetcode_count}
    - GitHub commits: {github_commits}
    - Codeforces contests participated: {codeforces_contests}
    - Current streak: {user.current_streak} days
    - Longest streak: {user.longest_streak} days
    
    Generate a personalized productivity insight and suggestion for improvement.
    Keep it concise and actionable.
    """
    
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=150
        )
        
        insight_content = response.choices[0].message.content.strip()
        
        insight = models.AIInsight(
            user_id=user_id,
            insight_type="productivity",
            content=insight_content
        )
        
        db.add(insight)
        db.commit()
    except Exception as e:
        print(f"Error generating AI insight: {e}")