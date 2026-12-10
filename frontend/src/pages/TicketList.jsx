import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import api from '../services/api'

const statusLabel = {
  open: 'باز',
  in_progress: 'در حال بررسی',
  waiting_for_customer: 'در انتظار مشتری',
  resolved: 'حل‌شده',
  closed: 'بسته‌شده',
}

const priorityLabel = {
  low: 'کم',
  medium: 'متوسط',
  high: 'بالا',
  urgent: 'فوری',
}

export default function TicketList() {
  const [tickets, setTickets] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    api.get('/tickets/')
      .then(res => {
        const data = res.data.results || res.data
        setTickets(Array.isArray(data) ? data : [])
      })
      .catch(() => setError('خطا در دریافت لیست تیکت‌ها'))
      .finally(() => setLoading(false))
  }, [])

  if (loading) return <div className="text-center mt-2">در حال بارگذاری...</div>
  if (error) return <div className="text-center mt-2" style={{ color: '#ef4444' }}>{error}</div>

  return (
    <div>
      <div className="flex justify-between items-center mb-2">
        <h2 style={{ fontSize: '1.4rem' }}>لیست تیکت‌ها</h2>
        <Link to="/tickets/new" className="btn btn-primary">+ تیکت جدید</Link>
      </div>

      <div className="card" style={{ padding: 0 }}>
        {tickets.length === 0 ? (
          <div className="text-center" style={{ padding: '2rem', color: '#6b7280' }}>
            هنوز تیکتی وجود ندارد
          </div>
        ) : (
          tickets.map(t => (
            <Link to={`/tickets/${t.id}`} key={t.id} className="ticket-item">
              <div className="ticket-title">#{t.id} — {t.title}</div>
              <div className="ticket-meta">
                <span className={`badge badge-${t.status}`}>{statusLabel[t.status] || t.status}</span>
                <span className={`badge badge-${t.priority}`}>{priorityLabel[t.priority] || t.priority}</span>
                <span>{t.category?.name}</span>
                <span>{new Date(t.created_at).toLocaleDateString('fa-IR')}</span>
              </div>
            </Link>
          ))
        )}
      </div>
    </div>
  )
}
