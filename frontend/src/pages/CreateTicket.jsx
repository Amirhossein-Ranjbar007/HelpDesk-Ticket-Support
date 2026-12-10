import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../services/api'

export default function CreateTicket() {
  const [form, setForm] = useState({ title: '', description: '', category: '', priority: 'medium' })
  const [categories, setCategories] = useState([])
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const navigate = useNavigate()

  useEffect(() => {
    // اگر endpoint دسته‌بندی داشتی اینجا بگیر
    // فعلاً هاردکد برای نمایش
    setCategories([
      { id: 1, name: 'فنی' },
      { id: 2, name: 'حساب کاربری' },
      { id: 3, name: 'پرداخت' },
      { id: 4, name: 'عمومی' },
    ])
  }, [])

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      const { data } = await api.post('/tickets/create/', {
        title: form.title,
        description: form.description,
        category: Number(form.category) || null,
        priority: form.priority,
      })

      if (file && data.id) {
        const fd = new FormData()
        fd.append('file', file)
        await api.post(`/tickets/${data.id}/attachments/`, fd, {
          headers: { 'Content-Type': 'multipart/form-data' }
        })
      }

      navigate(`/tickets/${data.id}`)
    } catch (err) {
      setError(err.response?.data?.detail || 'خطا در ایجاد تیکت')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <h2 style={{ marginBottom: '1.25rem' }}>ایجاد تیکت جدید</h2>
      <div className="card">
        {error && (
          <div style={{ background: '#fee2e2', color: '#991b1b', padding: '0.75rem', borderRadius: 8, marginBottom: '1rem' }}>
            {error}
          </div>
        )}
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>عنوان</label>
            <input className="form-control" value={form.title} onChange={e => setForm({...form, title: e.target.value})} required maxLength={150} />
          </div>
          <div className="form-group">
            <label>توضیحات</label>
            <textarea className="form-control" value={form.description} onChange={e => setForm({...form, description: e.target.value})} required />
          </div>
          <div className="form-group">
            <label>دسته‌بندی</label>
            <select className="form-control" value={form.category} onChange={e => setForm({...form, category: e.target.value})} required>
              <option value="">انتخاب کنید</option>
              {categories.map(c => <option key={c.id} value={c.id}>{c.name}</option>)}
            </select>
          </div>
          <div className="form-group">
            <label>اولویت</label>
            <select className="form-control" value={form.priority} onChange={e => setForm({...form, priority: e.target.value})}>
              <option value="low">کم</option>
              <option value="medium">متوسط</option>
              <option value="high">بالا</option>
              <option value="urgent">فوری</option>
            </select>
          </div>
          <div className="form-group">
            <label>پیوست تصویر (اختیاری)</label>
            <input className="form-control" type="file" accept="image/*" onChange={e => setFile(e.target.files[0])} />
          </div>
          <button className="btn btn-primary" disabled={loading}>
            {loading ? 'در حال ایجاد...' : 'ثبت تیکت'}
          </button>
        </form>
      </div>
    </div>
  )
}
