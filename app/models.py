from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Text, Float
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    streak_start = Column(DateTime, nullable=True)
    current_streak = Column(Integer, default=0)
    longest_streak = Column(Integer, default=0)

    # Relationships
    github_activities = relationship("GitHubActivity", back_populates="user")
    leetcode_activities = relationship("LeetCodeActivity", back_populates="user")
    codeforces_activities = relationship("CodeforcesActivity", back_populates="user")
    friends = relationship("Friend", back_populates="user", foreign_keys="Friend.user_id")
    notifications = relationship("Notification", back_populates="user")

class GitHubActivity(Base):
    __tablename__ = "github_activities"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    repo_name = Column(String)
    commit_count = Column(Integer, default=0)
    pr_count = Column(Integer, default=0)
    issue_count = Column(Integer, default=0)
    date = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="github_activities")

class LeetCodeActivity(Base):
    __tablename__ = "leetcode_activities"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    problem_title = Column(String)
    problem_slug = Column(String)
    difficulty = Column(String)  # Easy, Medium, Hard
    topics = Column(String)  # JSON string of topics
    solved_at = Column(DateTime, default=datetime.utcnow)
    time_taken = Column(Integer, nullable=True)  # in minutes

    user = relationship("User", back_populates="leetcode_activities")

class CodeforcesActivity(Base):
    __tablename__ = "codeforces_activities"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    contest_name = Column(String)
    contest_id = Column(String)
    rank = Column(Integer)
    rating_change = Column(Integer)
    new_rating = Column(Integer)
    problems_solved = Column(Integer)
    date = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="codeforces_activities")

class Friend(Base):
    __tablename__ = "friends"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    friend_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String, default="pending")  # pending, accepted, blocked

    user = relationship("User", back_populates="friends", foreign_keys=[user_id])
    friend = relationship("User", foreign_keys=[friend_id])

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    type = Column(String)  # streak, achievement, reminder
    message = Column(Text)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="notifications")

class AIInsight(Base):
    __tablename__ = "ai_insights"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    insight_type = Column(String)  # productivity, streak, performance
    content = Column(Text)
    generated_at = Column(DateTime, default=datetime.utcnow)

    user_id_fk = Column(Integer, ForeignKey("users.id"))