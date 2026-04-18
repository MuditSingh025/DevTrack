from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    current_streak: int
    longest_streak: int

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    username: str
    password: str

# GitHub schemas
class GitHubActivityBase(BaseModel):
    repo_name: str
    commit_count: int = 0
    pr_count: int = 0
    issue_count: int = 0

class GitHubActivityCreate(GitHubActivityBase):
    pass

class GitHubActivity(GitHubActivityBase):
    id: int
    user_id: int
    date: datetime

    class Config:
        from_attributes = True

# LeetCode schemas
class LeetCodeActivityBase(BaseModel):
    problem_title: str
    problem_slug: str
    difficulty: str
    topics: str
    time_taken: Optional[int] = None

class LeetCodeActivityCreate(LeetCodeActivityBase):
    pass

class LeetCodeActivity(LeetCodeActivityBase):
    id: int
    user_id: int
    solved_at: datetime

    class Config:
        from_attributes = True

# Codeforces schemas
class CodeforcesActivityBase(BaseModel):
    contest_name: str
    contest_id: str
    rank: int
    rating_change: int
    new_rating: int
    problems_solved: int

class CodeforcesActivityCreate(CodeforcesActivityBase):
    pass

class CodeforcesActivity(CodeforcesActivityBase):
    id: int
    user_id: int
    date: datetime

    class Config:
        from_attributes = True

# Friend schemas
class FriendBase(BaseModel):
    friend_id: int

class FriendCreate(FriendBase):
    pass

class Friend(FriendBase):
    id: int
    user_id: int
    status: str

    class Config:
        from_attributes = True

# Notification schemas
class NotificationBase(BaseModel):
    type: str
    message: str

class Notification(NotificationBase):
    id: int
    user_id: int
    is_read: bool
    created_at: datetime

    class Config:
        from_attributes = True

# AI Insight schemas
class AIInsightBase(BaseModel):
    insight_type: str
    content: str

class AIInsight(AIInsightBase):
    id: int
    user_id: int
    generated_at: datetime

    class Config:
        from_attributes = True

# Analytics schemas
class AnalyticsResponse(BaseModel):
    total_problems_solved: int
    github_commits: int
    current_streak: int
    longest_streak: int
    favorite_topics: List[str]
    performance_trend: str

class LeaderboardEntry(BaseModel):
    username: str
    score: int
    rank: int

class LeaderboardResponse(BaseModel):
    entries: List[LeaderboardEntry]

# Token schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None