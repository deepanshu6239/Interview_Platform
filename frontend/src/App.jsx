
import { BrowserRouter, Routes, Route, Link, Navigate } from 'react-router-dom'
import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'

function ProtectedRoute({ children }) {
  const token = localStorage.getItem('access_token')

  return token ? children : <Navigate to="/login" replace />
}

function Home() {
  return (
    <div className="min-h-screen bg-slate-950 text-white">
      <nav className="flex justify-between items-center px-10 py-5 border-b border-slate-800">
        <h1 className="text-2xl font-bold text-blue-400">
          Interview Platform
        </h1>

        <div className="flex gap-5 items-center">
          <Link to="/login">Login</Link>
          <Link to="/register" className="bg-blue-600 px-5 py-2 rounded-lg">
            Get Started
          </Link>
        </div>
      </nav>

      <main className="max-w-5xl mx-auto text-center px-6 py-28">
        <p className="text-blue-400 font-semibold mb-5">
          LIVE TECHNICAL INTERVIEW PLATFORM
        </p>

        <h2 className="text-5xl font-bold leading-tight">
          Build Skills. <span className="text-blue-400">Prove Talent.</span>
          <br />
          Get Hired.
        </h2>

        <p className="text-slate-400 mt-6 text-lg">
          Conduct technical interviews, solve coding challenges and evaluate
          candidates with isolated code execution.
        </p>

        <div className="flex justify-center gap-4 mt-10">
          <Link to="/register" className="bg-blue-600 px-7 py-3 rounded-lg">
            Create Account
          </Link>
          <Link to="/login" className="border border-slate-600 px-7 py-3 rounded-lg">
            Login
          </Link>
        </div>
      </main>
    </div>
  )
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />

        <Route
          path="/dashboard"
          element={
            <ProtectedRoute>
              <Dashboard />
            </ProtectedRoute>
          }
        />
      </Routes>
    </BrowserRouter>
  )
}

export default App
