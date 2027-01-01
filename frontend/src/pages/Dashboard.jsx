
import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'

function Dashboard() {
  const navigate = useNavigate()

  const [user, setUser] = useState(null)
  const [interviews, setInterviews] = useState([])
  const [questions, setQuestions] = useState([])
  const [submissions, setSubmissions] = useState([])

  const [loading, setLoading] = useState(true)
  const [creating, setCreating] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  // Interview form states
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [candidateEmail, setCandidateEmail] = useState('')
  const [scheduledAt, setScheduledAt] = useState('')
  const [duration, setDuration] = useState(60)

  const handleLogout = () => {
    localStorage.removeItem('access_token')
    navigate('/login', { replace: true })
  }

  // Fetch dashboard data
  useEffect(() => {
    const fetchDashboardData = async () => {
      const token = localStorage.getItem('access_token')

      if (!token) {
        navigate('/login', { replace: true })
        return
      }

      const headers = {
        Authorization: `Bearer ${token}`,
      }

      try {
        // Get logged-in user
        const userResponse = await fetch(
          `${import.meta.env.VITE_API_URL}/auth/me`,
          { headers }
        )

        if (userResponse.status === 401) {
          localStorage.removeItem('access_token')
          navigate('/login', { replace: true })
          return
        }

        if (!userResponse.ok) {
          throw new Error('Unable to load user profile')
        }

        const userData = await userResponse.json()
        setUser(userData)

        // Get interviews
        const interviewResponse = await fetch(
          `${import.meta.env.VITE_API_URL}/interviews/`,
          { headers }
        )

        if (interviewResponse.status === 401) {
          localStorage.removeItem('access_token')
          navigate('/login', { replace: true })
          return
        }

        if (!interviewResponse.ok) {
          throw new Error('Unable to load interviews')
        }

        const interviewData = await interviewResponse.json()
        setInterviews(interviewData)

        // Get questions
        const questionResults = await Promise.all(
          interviewData.map(async (interview) => {
            const response = await fetch(
              `${import.meta.env.VITE_API_URL}/questions/${interview.id}`,
              { headers }
            )

            if (!response.ok) {
              throw new Error('Unable to load coding questions')
            }

            return response.json()
          })
        )

        setQuestions(questionResults.flat())

        // Submissions are available for candidates
        if (userData.role === 'candidate') {
          const submissionResponse = await fetch(
            `${import.meta.env.VITE_API_URL}/submissions/`,
            { headers }
          )

          if (submissionResponse.status === 401) {
            localStorage.removeItem('access_token')
            navigate('/login', { replace: true })
            return
          }

          if (!submissionResponse.ok) {
            throw new Error('Unable to load submissions')
          }

          const submissionData = await submissionResponse.json()
          setSubmissions(submissionData)
        }
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchDashboardData()
  }, [navigate])

  // Create interview using candidate email
  const handleCreateInterview = async (e) => {
    e.preventDefault()

    setCreating(true)
    setError('')
    setSuccess('')

    const token = localStorage.getItem('access_token')

    const headers = {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json',
    }

    try {
      // Find candidate
      const candidateResponse = await fetch(
        `${import.meta.env.VITE_API_URL}/users/candidates?email=${encodeURIComponent(candidateEmail)}`,
        { headers }
      )

      const candidateData = await candidateResponse.json()

      if (!candidateResponse.ok) {
        throw new Error(
          candidateData.detail || 'Candidate not found'
        )
      }

      // Create interview
      const interviewResponse = await fetch(
        `${import.meta.env.VITE_API_URL}/interviews/`,
        {
          method: 'POST',
          headers,
          body: JSON.stringify({
            title,
            description: description || null,
            candidate_id: candidateData.id,
            scheduled_at: new Date(scheduledAt).toISOString(),
            duration_minutes: Number(duration),
          }),
        }
      )

      const interviewData = await interviewResponse.json()

      if (!interviewResponse.ok) {
        throw new Error(
          interviewData.detail || 'Unable to create interview'
        )
      }

      setInterviews((prev) => [...prev, interviewData])

      setTitle('')
      setDescription('')
      setCandidateEmail('')
      setScheduledAt('')
      setDuration(60)

      setSuccess(
        `Interview created successfully for ${candidateData.full_name}!`
      )
    } catch (err) {
      setError(err.message)
    } finally {
      setCreating(false)
    }
  }

  return (
    <div className="min-h-screen bg-slate-950 text-white">

      {/* Navigation */}
      <nav className="flex justify-between items-center px-10 py-5 border-b border-slate-800">
        <h1 className="text-2xl font-bold text-blue-400">
          Interview Platform
        </h1>

        <button
          onClick={handleLogout}
          className="bg-red-600 px-5 py-2 rounded-lg hover:bg-red-700"
        >
          Logout
        </button>
      </nav>

      <main className="max-w-6xl mx-auto px-8 py-12">

        {/* Welcome */}
        <h2 className="text-3xl font-bold">
          Dashboard
        </h2>

        <p className="text-slate-400 mt-2">
          Welcome, {user?.full_name || 'User'}!
        </p>

        <p className="text-blue-400 mt-1 capitalize">
          Role: {user?.role || 'Loading...'}
        </p>

        {/* Statistics */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-10">

          <div className="bg-slate-900 border border-slate-800 p-6 rounded-xl">
            <h3 className="text-slate-400">
              Total Interviews
            </h3>

            <p className="text-4xl font-bold mt-3">
              {loading ? '...' : interviews.length}
            </p>
          </div>

          <div className="bg-slate-900 border border-slate-800 p-6 rounded-xl">
            <h3 className="text-slate-400">
              Coding Questions
            </h3>

            <p className="text-4xl font-bold mt-3">
              {loading ? '...' : questions.length}
            </p>
          </div>

          {user?.role === 'candidate' && (
            <div className="bg-slate-900 border border-slate-800 p-6 rounded-xl">
              <h3 className="text-slate-400">
                Submissions
              </h3>

              <p className="text-4xl font-bold mt-3">
                {loading ? '...' : submissions.length}
              </p>
            </div>
          )}
        </div>

        {/* Create Interview - Interviewer Only */}
        {user?.role === 'interviewer' && (
          <section className="mt-10 bg-slate-900 border border-slate-800 p-8 rounded-xl">

            <h3 className="text-xl font-semibold mb-6">
              Create New Interview
            </h3>

            <form
              onSubmit={handleCreateInterview}
              className="space-y-5"
            >

              <input
                type="text"
                placeholder="Interview Title"
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                required
                minLength={3}
                maxLength={150}
                className="w-full bg-slate-800 border border-slate-700 rounded-lg p-3 text-white"
              />

              <textarea
                placeholder="Interview Description"
                value={description}
                onChange={(e) => setDescription(e.target.value)}
                className="w-full bg-slate-800 border border-slate-700 rounded-lg p-3 text-white"
              />

              <input
                type="email"
                placeholder="Candidate Email"
                value={candidateEmail}
                onChange={(e) => setCandidateEmail(e.target.value)}
                required
                className="w-full bg-slate-800 border border-slate-700 rounded-lg p-3 text-white"
              />

              <div>
                <label className="block text-slate-400 mb-2">
                  Scheduled Date and Time
                </label>

                <input
                  type="datetime-local"
                  value={scheduledAt}
                  onChange={(e) => setScheduledAt(e.target.value)}
                  required
                  className="w-full bg-slate-800 border border-slate-700 rounded-lg p-3 text-white"
                />
              </div>

              <input
                type="number"
                min="1"
                value={duration}
                onChange={(e) => setDuration(e.target.value)}
                required
                placeholder="Duration in minutes"
                className="w-full bg-slate-800 border border-slate-700 rounded-lg p-3 text-white"
              />

              <button
                type="submit"
                disabled={creating}
                className="bg-blue-600 hover:bg-blue-700 disabled:opacity-50 px-6 py-3 rounded-lg font-semibold"
              >
                {creating ? 'Creating...' : 'Create Interview'}
              </button>

            </form>
          </section>
        )}

        {/* Messages */}
        {error && (
          <p className="text-red-400 mt-6">
            {error}
          </p>
        )}

        {success && (
          <p className="text-green-400 mt-6">
            {success}
          </p>
        )}

        {/* Interviews */}
        <section className="mt-10 bg-slate-900 border border-slate-800 p-8 rounded-xl">

          <h3 className="text-xl font-semibold mb-6">
            Your Interviews
          </h3>

          {loading && (
            <p className="text-slate-400">
              Loading dashboard...
            </p>
          )}

          {!loading && interviews.length === 0 && (
            <p className="text-slate-400">
              No interviews found.
            </p>
          )}

          {!loading && interviews.map((interview) => (
            <div
              key={interview.id}
              className="border border-slate-700 rounded-lg p-5 mb-4"
            >
              <h4 className="text-lg font-semibold">
                {interview.title}
              </h4>

              <p className="text-slate-400 mt-2">
                {interview.description || 'No description available'}
              </p>

              <p className="text-blue-400 mt-3">
                Status: {interview.status}
              </p>

              <p className="text-slate-500 text-sm mt-2">
                Scheduled: {new Date(interview.scheduled_at).toLocaleString()}
              </p>

              <p className="text-slate-500 text-sm">
                Duration: {interview.duration_minutes} minutes
              </p>
            </div>
          ))}
        </section>

        {/* Coding Questions */}
        <section className="mt-8 bg-slate-900 border border-slate-800 p-8 rounded-xl">

          <h3 className="text-xl font-semibold mb-6">
            Coding Questions
          </h3>

          {!loading && questions.length === 0 && (
            <p className="text-slate-400">
              No coding questions found.
            </p>
          )}

          {!loading && questions.map((question) => (
            <div
              key={question.id}
              className="border border-slate-700 rounded-lg p-5 mb-4"
            >
              <div className="flex justify-between gap-3 flex-wrap">
                <h4 className="font-semibold">
                  {question.title}
                </h4>

                <span className="text-blue-400 capitalize">
                  {question.difficulty}
                </span>
              </div>

              <p className="text-slate-400 mt-2">
                {question.description}
              </p>
            </div>
          ))}
        </section>

        {/* Submission History - Candidate Only */}
        {user?.role === 'candidate' && (
          <section className="mt-8 bg-slate-900 border border-slate-800 p-8 rounded-xl">

            <h3 className="text-xl font-semibold mb-6">
              Submission History
            </h3>

            {!loading && submissions.length === 0 && (
              <p className="text-slate-400">
                No submissions found.
              </p>
            )}

            {!loading && submissions.map((submission) => (
              <div
                key={submission.id}
                className="border border-slate-700 rounded-lg p-5 mb-4"
              >
                <div className="flex justify-between gap-3 flex-wrap">
                  <h4 className="font-semibold">
                    Submission #{submission.id}
                  </h4>

                  <span className="text-blue-400 capitalize">
                    {submission.status.replaceAll('_', ' ')}
                  </span>
                </div>

                <p className="text-slate-400 mt-2">
                  Question ID: {submission.question_id}
                </p>

                <p className="text-slate-400">
                  Language: {submission.language}
                </p>

                <p className="text-slate-500 text-sm mt-2">
                  Submitted: {new Date(submission.created_at).toLocaleString()}
                </p>

                {submission.stdout && (
                  <p className="text-green-400 mt-3 text-sm">
                    {submission.stdout}
                  </p>
                )}

                {submission.stderr && (
                  <p className="text-red-400 mt-2 text-sm whitespace-pre-wrap">
                    {submission.stderr}
                  </p>
                )}
              </div>
            ))}
          </section>
        )}

      </main>
    </div>
  )
}

export default Dashboard




