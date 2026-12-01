import { useState, useEffect } from 'react'
import './App.css'

const categories = [
  'Phishing',
  'Malware',
  'Unauthorized Access',
  'Data Breach',
  'Other'
]

const severities = [
  'Low', 'Medium', 'High', 'Critical'
]

const statuses = [
  'Open', 'Investigating', 'Resolved'
]

const emptyForm = {
  title: '',
  description: '',
  category: 'Phishing',
  severity: 'Low'
}

function App() {
  const [incidents, setIncidents] = useState([])
  const [form, setForm] = useState(emptyForm)
  const [search, setSearch] = useState('')
  const [filter, setFilter] = useState('All')
  const [error, setError] = useState('')
  const [online, setOnline] = useState(false)
  const [showForm, setShowForm] = useState(false)

  async function loadIncidents() {
    try {
      const response = await fetch('/api/incidents')

      if (!response.ok) {
        throw new Error('Unable to retrieve incidents')
      }

      const data = await response.json()

      setIncidents(data)
      setOnline(true)
      setError('')
    } catch (err) {
      setOnline(false)
      setError(err.message)
    }
  }

  useEffect(() => {
    loadIncidents()
  }, [])

  function handleChange(event) {
    const { name, value } = event.target

    setForm(previous => ({
      ...previous,
      [name]: value
    }))
  }

  async function createIncident(event) {
    event.preventDefault()

    try {
      const response = await fetch('/api/incidents', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(form)
      })

      if (!response.ok) {
        throw new Error('Unable to create incident')
      }

      setForm(emptyForm)
      setShowForm(false)
      await loadIncidents()
    } catch (err) {
      setError(err.message)
    }
  }

  async function updateStatus(id, status) {
    try {
      const response = await fetch(
        `/api/incidents/${id}`,
        {
          method: 'PATCH',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({ status })
        }
      )

      if (!response.ok) {
        throw new Error('Unable to update incident')
      }

      await loadIncidents()
    } catch (err) {
      setError(err.message)
    }
  }

  const active = incidents.filter(
    incident => incident.status !== 'Resolved'
  ).length

  const critical = incidents.filter(
    incident =>
      incident.severity === 'Critical' &&
      incident.status !== 'Resolved'
  ).length

  const resolved = incidents.filter(
    incident => incident.status === 'Resolved'
  ).length

  const visibleIncidents = incidents.filter(incident => {
    const query = search.toLowerCase()

    const matchesSearch =
      incident.title.toLowerCase().includes(query) ||
      incident.description.toLowerCase().includes(query) ||
      incident.category.toLowerCase().includes(query)

    const matchesFilter =
      filter === 'All' || incident.severity === filter

    return matchesSearch && matchesFilter
  })

  return (
    <main className="dashboard">

      <header>
        <div>
          <h1>CyberIncident Tracker</h1>
          <p>Cybersecurity Incident Management System</p>
        </div>

        <span className={online ? 'online' : 'offline'}>
          ● {online ? 'API Online' : 'API Offline'}
        </span>
      </header>

      {error && <div className="error">{error}</div>}

      <section className="stats">
        <div className="stat total">
          <span>Total Incidents</span>
          <h2>{incidents.length}</h2>
        </div>

        <div className="stat active">
          <span>Active Incidents</span>
          <h2>{active}</h2>
        </div>

        <div className="stat critical">
          <span>Active Critical Incidents</span>
          <h2>{critical}</h2>
        </div>

        <div className="stat resolved">
          <span>Resolved Incidents</span>
          <h2>{resolved}</h2>
        </div>
      </section>

      <section className="panel">

        <div className="section-heading">
          <h2>Incident Registry</h2>

          <button onClick={() => setShowForm(!showForm)}>
            {showForm ? 'Cancel' : '+ Report Incident'}
          </button>
        </div>

        {showForm && (
          <form onSubmit={createIncident}>
            <h3>Report New Incident</h3>

            <label>Incident Title</label>
            <input
              name="title"
              value={form.title}
              onChange={handleChange}
              maxLength={150}
              required
            />

            <label>Description</label>
            <textarea
              name="description"
              value={form.description}
              onChange={handleChange}
              maxLength={2000}
              required
            />

            <label>Category</label>
            <select
              name="category"
              value={form.category}
              onChange={handleChange}
            >
              {categories.map(category => (
                <option key={category}>{category}</option>
              ))}
            </select>

            <label>Severity</label>
            <select
              name="severity"
              value={form.severity}
              onChange={handleChange}
            >
              {severities.map(severity => (
                <option key={severity}>{severity}</option>
              ))}
            </select>

            <button type="submit">Submit Incident</button>
          </form>
        )}

        <div className="filters">
          <input
            placeholder="Search incidents..."
            value={search}
            onChange={event => setSearch(event.target.value)}
          />

          <select
            value={filter}
            onChange={event => setFilter(event.target.value)}
          >
            <option value="All">All Severities</option>

            {severities.map(severity => (
              <option key={severity}>{severity}</option>
            ))}
          </select>

          <button onClick={loadIncidents}>Refresh</button>
        </div>

        <div className="table-container">
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Incident</th>
                <th>Category</th>
                <th>Severity</th>
                <th>Status</th>
                <th>Created (UTC)</th>
              </tr>
            </thead>

            <tbody>
              {visibleIncidents.map(incident => (
                <tr key={incident.id}>
                  <td>#{incident.id}</td>

                  <td>
                    <strong>{incident.title}</strong>
                    <p>{incident.description}</p>
                  </td>

                  <td>{incident.category}</td>

                  <td>
                    <span className={
                      `severity ${incident.severity.toLowerCase()}`
                    }>
                      {incident.severity}
                    </span>
                  </td>

                  <td>
                    <select
                      value={incident.status}
                      onChange={event =>
                        updateStatus(
                          incident.id,
                          event.target.value
                        )
                      }
                    >
                      {statuses.map(status => (
                        <option key={status}>{status}</option>
                      ))}
                    </select>
                  </td>

                  <td>{incident.created_at}</td>
                </tr>
              ))}
            </tbody>
          </table>

          {visibleIncidents.length === 0 && (
            <p className="empty">No incidents found.</p>
          )}
        </div>
      </section>

      <footer>
        CyberIncident Tracker | Cybersecurity Portfolio Project
      </footer>

    </main>
  )
}

export default App
