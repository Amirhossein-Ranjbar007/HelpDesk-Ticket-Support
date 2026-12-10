import { useEffect, useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import api from '../services/api'
import { useAuth } from '../hooks/useAuth'

const statusLabel = {
  open: 'باز',
  in_progress: 'در حال بررسی',
  waiting_for_customer: 'در انتظار مشتری',
  resolved: 'حل‌شده',
  closed: 'بسته‌شده',
}

export default function TicketDetail() {
  const { id } = useParams()
  const { user } = useAuth()
  const [ticket, setTicket] = useState(null)
  const [comments, setComments] = useState([])
  const [newComment, setNewComment] = useState('')
  const [isInternal, setIsInternal] = useState(false)
  const [replyTo, setReplyTo] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const load = async () => {
    try {
      const [tRes, cRes] = await Promise.all([
        api.get(`/tickets/${id}/`),
        api.get(`/api/tickets/${id}/comments/`)
      ])
      setTicket(tRes.data)
      setComments(cRes.data)
    } catch (err) {
      setError('خطا در بارگذاری تیکت')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => { load() }, [id])

  const submitComment = async (e) => {
    e.preventDefault()
    if (!newComment.trim()) return
    try {
      await api.post(`/api/tickets/${id}/comments/`, {
        text: newComment,
        is_internal: isInternal,
        parent: replyTo
      })
      setNewComment('')
      setIsInternal(false)
      setReplyTo(null)
      load()
    } catch (err) {
      alert(err.response?.data?.detail || 'خطا در ثبت کامنت')
    }
  }

  const changeStatus = async (status) => {
    try {
      await api.post(`/tickets/${id}/status/`, { status })
      load()
    } catch (err) {
      alert(err.response?.data?.detail || 'خطا در تغییر وضعیت')
    }
  }

  if (loading) return <div className="text-center">در حال بارگذاری...</div>
  if (error || !ticket) return <div className="text-center" style={{ color: '#ef4444' }}>{error || 'تیکت یافت نشد'}</div>

  const canChangeStatus = user?.role === 'agent' || user?.role === 'admin'

  return (
    <div>
      <Link to="/" style={{ color: '#10b981', fontSize: '0.9rem' }}>← بازگشت به لیست</Link>

      <div className="card mt-2">
        <div className="card-header">
          <h2 style={{ fontSize: '1.25rem' }}>#{ticket.id} — {ticket.title}</h2>
          <span className={`badge badge-${ticket.status}`}>{statusLabel[ticket.status]}</span>
        </div>

        <p style={{ marginBottom: '1rem', whiteSpace: 'pre-wrap' }}>{ticket.description}</p>

        <div className="ticket-meta" style={{ marginBottom: '1rem' }}>
          <span>اولویت: {ticket.priority}</span>
          <span>دسته: {ticket.category?.name || '-'}</span>
          <span>ایجادکننده: {ticket.created_by?.username}</span>
          <span>مسئول: {ticket.assigned_to?.username || '—'}</span>
          <span>{new Date(ticket.created_at).toLocaleString('fa-IR')}</span>
        </div>

        {ticket.attachments?.length > 0 && (
          <div style={{ marginBottom: '1rem' }}>
            <strong>پیوست‌ها:</strong>
            <div className="flex gap-1" style={{ marginTop: 8, flexWrap: 'wrap' }}>
              {ticket.attachments.map(a => (
                <a key={a.id} href={a.file_url || a.file} target="_blank" rel="noreferrer">
                  <img src={a.file_url || a.file} alt="attachment" style={{ width: 80, height: 80, objectFit: 'cover', borderRadius: 8, border: '1px solid #d1d5db' }} />
                </a>
              ))}
            </div>
          </div>
        )}

        {canChangeStatus && (
          <div className="flex gap-1" style={{ flexWrap: 'wrap' }}>
            {['in_progress', 'waiting_for_customer', 'resolved', 'closed'].map(s => (
              <button key={s} className="btn btn-sm btn-outline" onClick={() => changeStatus(s)}>
                {statusLabel[s]}
              </button>
            ))}
          </div>
        )}
      </div>

      {/* Comments */}
      <div className="card">
        <h3 style={{ marginBottom: '1rem' }}>گفتگوها ({comments.length})</h3>

        {comments.map(c => (
          <div key={c.id}>
            <div className={`comment ${c.is_internal ? 'internal' : ''}`}>
              <div className="comment-header">
                <span className="comment-author">
                  {c.author?.username} ({c.author?.role})
                  {c.is_internal && <span style={{ color: '#d97706', marginRight: 6 }}>• داخلی</span>}
                </span>
                <span style={{ color: '#6b7280' }}>{new Date(c.created_at).toLocaleString('fa-IR')}</span>
              </div>
              <p style={{ whiteSpace: 'pre-wrap' }}>{c.text}</p>
              <button className="btn btn-sm btn-outline mt-1" onClick={() => setReplyTo(c.id)}>
                پاسخ
              </button>
            </div>

            {c.replies?.length > 0 && (
              <div className="comment-replies">
                {c.replies.map(r => (
                  <div key={r.id} className={`comment ${r.is_internal ? 'internal' : ''}`}>
                    <div className="comment-header">
                      <span className="comment-author">{r.author?.username}</span>
                      <span style={{ color: '#6b7280' }}>{new Date(r.created_at).toLocaleString('fa-IR')}</span>
                    </div>
                    <p>{r.text}</p>
                  </div>
                ))}
              </div>
            )}
          </div>
        ))}

        <form onSubmit={submitComment} className="mt-2">
          {replyTo && (
            <div style={{ fontSize: '0.85rem', color: '#059669', marginBottom: 6 }}>
              در حال پاسخ به کامنت #{replyTo}
              <button type="button" style={{ marginRight: 8, color: '#ef4444', background: 'none', border: 'none', cursor: 'pointer' }} onClick={() => setReplyTo(null)}>
                انصراف
              </button>
            </div>
          )}
          <div className="form-group">
            <textarea
              className="form-control"
              value={newComment}
              onChange={e => setNewComment(e.target.value)}
              placeholder="پاسخ خود را بنویسید..."
              required
            />
          </div>
          {(user?.role === 'agent' || user?.role === 'admin') && (
            <label style={{ display: 'flex', alignItems: 'center', gap: 6, marginBottom: 10, fontSize: '0.9rem' }}>
              <input type="checkbox" checked={isInternal} onChange={e => setIsInternal(e.target.checked)} />
              کامنت داخلی (فقط پشتیبانی)
            </label>
          )}
          <button className="btn btn-primary" type="submit">ارسال</button>
        </form>
      </div>
    </div>
  )
}
