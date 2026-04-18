import { Routes, Route, NavLink } from 'react-router-dom'
import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'

function App() {
  return (
    <div className="app-shell">
      <aside className="side-panel">
        <div className="brand">DevTrack</div>
        <p className="brand-subtitle">Developer productivity hub</p>
        <nav>
          <NavLink to="/" end>Login</NavLink>
          <NavLink to="/register">Register</NavLink>
          <NavLink to="/dashboard">Dashboard</NavLink>
        </nav>
      </aside>

      <main className="content-panel">
        <header>
          <h1>Dark-mode developer dashboard</h1>
          <p>Track GitHub, LeetCode, Codeforces, streaks, and friends.</p>
        </header>

        <Routes>
          <Route path="/" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/dashboard" element={<Dashboard />} />
        </Routes>
      </main>
    </div>
  )
}

export default App
