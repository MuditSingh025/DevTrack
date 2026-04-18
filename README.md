# DevTrack - Developer Activity & Productivity Tracker

A comprehensive backend API for tracking developer productivity across multiple platforms including GitHub, LeetCode, and Codeforces.

## Features

- **Multi-platform Tracking**: Monitor activity on GitHub, LeetCode, and Codeforces
- **Analytics Dashboard**: Get insights into your coding patterns and productivity
- **Streak Tracking**: Maintain and track coding streaks
- **Leaderboard**: Compete with friends
- **AI-Powered Insights**: Receive personalized productivity recommendations
- **Email Notifications**: Get notified about streaks and milestones

## Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT tokens
- **AI**: OpenAI API for insights
- **Migrations**: Alembic

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd devtrack
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file with:
   ```
   DATABASE_URL=postgresql://user:password@localhost/devtrack
   SECRET_KEY=your-secret-key-here
   OPENAI_API_KEY=your-openai-api-key
   ```

5. **Set up PostgreSQL database**
   Create a database named `devtrack`

6. **Run database migrations**
   ```bash
   alembic upgrade head
   ```

7. **Start the server**
   ```bash
   uvicorn app.main:app --reload
   ```

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user

### Activities
- `POST /activities/github` - Add GitHub activity
- `POST /activities/leetcode` - Add LeetCode activity
- `POST /activities/codeforces` - Add Codeforces activity
- `GET /activities/github` - Get GitHub activities
- `GET /activities/leetcode` - Get LeetCode activities
- `GET /activities/codeforces` - Get Codeforces activities

### Dashboard
- `GET /dashboard/analytics` - Get user analytics
- `GET /dashboard/leaderboard` - Get friends leaderboard
- `GET /dashboard/streak` - Get streak information

### Friends
- `POST /friends/request` - Send friend request
- `POST /friends/accept/{friend_id}` - Accept friend request
- `GET /friends/` - Get friends list

### Notifications
- `GET /notifications/` - Get notifications
- `PUT /notifications/{id}/read` - Mark notification as read

### AI Insights
- `GET /insights/` - Get AI-generated insights
- `POST /insights/generate` - Generate new insight

## API Documentation

Once the server is running, visit `http://localhost:8000/docs` for interactive API documentation.

## Frontend

A simple React + Vite dashboard has been added under the `frontend/` folder.

To run the frontend:

```bash
cd frontend
npm install
npm run dev
```

The frontend proxies `/api` requests to `http://localhost:8000` by default.

### Fallback Dashboard

If Node.js is not available, the FastAPI backend serves a basic HTML dashboard at `http://localhost:8000`.

## Development

- Run tests: `pytest`
- Format code: `black .`
- Lint code: `flake8`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests
5. Submit a pull request

## License

MIT License