import { useEffect, useState } from 'react'

function SmallCard({ title, value, subtitle }) {
  return (
    <div className="small-card">
      <p className="card-label">{title}</p>
      <h3>{value}</h3>
      <p className="card-subtitle">{subtitle}</p>
    </div>
  )
}

export default function Dashboard() {
  const token = localStorage.getItem('devtrack_token')
  const [activities, setActivities] = useState([])

  useEffect(() => {
    if (!token) return

    fetch('/api/activities/github', {
      headers: { Authorization: `Bearer ${token}` }
    })
      .then((res) => res.json())
      .then((data) => setActivities(data))
      .catch(() => setActivities([]))
  }, [token])

  return (
    <section className="dashboard-grid">
      <div className="card hero-card">
        <h2>Dashboard</h2>
        <p>Quick insight into your latest developer activity.</p>
      </div>

      <SmallCard title="GitHub commits" value={activities.reduce((sum, item) => sum + item.commit_count, 0)} subtitle="Total commits" />
      <SmallCard title="Pull requests" value={activities.reduce((sum, item) => sum + item.pr_count, 0)} subtitle="Total PRs" />
      <SmallCard title="Issues" value={activities.reduce((sum, item) => sum + item.issue_count, 0)} subtitle="Total issues" />

      <div className="card activity-card">
        <div className="card-header">
          <h3>Recent GitHub activity</h3>
        </div>
        <div className="activity-list">
          {activities.length ? (
            activities.slice(0, 5).map((activity) => (
              <div key={activity.id} className="activity-row">
                <div>
                  <strong>{activity.repo_name}</strong>
                  <p>{new Date(activity.date).toLocaleDateString()}</p>
                </div>
                <div className="activity-stats">
                  <span>💻 {activity.commit_count}</span>
                  <span>🔀 {activity.pr_count}</span>
                  <span>🐞 {activity.issue_count}</span>
                </div>
              </div>
            ))
          ) : (
            <p className="empty-state">No activity found. Add some GitHub activity to see it here.</p>
          )}
        </div>
      </div>

      <div className="card insight-card">
        <h3>AI insight</h3>
        <p>Use your GitHub activity to power streak tracking and productivity reminders.</p>
      </div>
    </section>
  )
}
