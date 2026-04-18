from sqlalchemy.orm import Session
from sqlalchemy import func
from .. import models, schemas
from typing import List
import json

def get_user_analytics(db: Session, user_id: int) -> schemas.AnalyticsResponse:
    # Total problems solved (LeetCode + Codeforces)
    leetcode_count = db.query(func.count(models.LeetCodeActivity.id)).filter(
        models.LeetCodeActivity.user_id == user_id
    ).scalar()
    
    codeforces_problems = db.query(func.sum(models.CodeforcesActivity.problems_solved)).filter(
        models.CodeforcesActivity.user_id == user_id
    ).scalar() or 0
    
    total_problems = leetcode_count + codeforces_problems
    
    # GitHub commits
    github_commits = db.query(func.sum(models.GitHubActivity.commit_count)).filter(
        models.GitHubActivity.user_id == user_id
    ).scalar() or 0
    
    # Streaks
    user = db.query(models.User).filter(models.User.id == user_id).first()
    current_streak = user.current_streak
    longest_streak = user.longest_streak
    
    # Favorite topics (from LeetCode)
    topics_count = {}
    leetcode_activities = db.query(models.LeetCodeActivity).filter(
        models.LeetCodeActivity.user_id == user_id
    ).all()
    
    for activity in leetcode_activities:
        topics = json.loads(activity.topics) if activity.topics else []
        for topic in topics:
            topics_count[topic] = topics_count.get(topic, 0) + 1
    
    favorite_topics = sorted(topics_count.keys(), key=lambda x: topics_count[x], reverse=True)[:5]
    
    # Performance trend (simplified)
    performance_trend = "Improving"  # Could be more sophisticated
    
    return schemas.AnalyticsResponse(
        total_problems_solved=total_problems,
        github_commits=github_commits,
        current_streak=current_streak,
        longest_streak=longest_streak,
        favorite_topics=favorite_topics,
        performance_trend=performance_trend
    )

def get_leaderboard(db: Session, user_id: int) -> schemas.LeaderboardResponse:
    # Get friends
    friends = db.query(models.Friend).filter(
        models.Friend.user_id == user_id,
        models.Friend.status == "accepted"
    ).all()
    
    friend_ids = [friend.friend_id for friend in friends] + [user_id]
    
    # Calculate scores (simplified: problems solved + commits)
    users_scores = []
    for fid in friend_ids:
        user = db.query(models.User).filter(models.User.id == fid).first()
        
        leetcode_count = db.query(func.count(models.LeetCodeActivity.id)).filter(
            models.LeetCodeActivity.user_id == fid
        ).scalar()
        
        codeforces_problems = db.query(func.sum(models.CodeforcesActivity.problems_solved)).filter(
            models.CodeforcesActivity.user_id == fid
        ).scalar() or 0
        
        github_commits = db.query(func.sum(models.GitHubActivity.commit_count)).filter(
            models.GitHubActivity.user_id == fid
        ).scalar() or 0
        
        score = leetcode_count + codeforces_problems + github_commits
        
        users_scores.append({
            "username": user.username,
            "score": score
        })
    
    # Sort by score
    users_scores.sort(key=lambda x: x["score"], reverse=True)
    
    entries = []
    for i, user_score in enumerate(users_scores, 1):
        entries.append(schemas.LeaderboardEntry(
            username=user_score["username"],
            score=user_score["score"],
            rank=i
        ))
    
    return schemas.LeaderboardResponse(entries=entries)