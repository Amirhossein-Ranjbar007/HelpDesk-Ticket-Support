import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import api from '../services/api'
import { useAuth } from '../hooks/useAuth'

export default function Register() {
  const [step, setStep] = useState(1)
  const [form, setForm] = useState({ phone: '', username: '', password: '' })
  const [otp, setOtp] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [testOtp, setTestOtp] = useState('')
  const { login } = useAuth()
  const navigate = useNavigate()

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value })

  const requestOtp = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      const { data } = await api.post('/users/register/', form)
      setTestOtp(data.otp_for_test || '')
      setStep(2)
    } catch (err) {
      setError(err.response?.data?.detail || Object.values(err.response?.data || {})[0] || 'خطا در ثبت‌نام')
    } finally {
      setLoading(false)
    }
  }

  const verifyOtp = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      const { data } = await api.post('/users/verify-register', { phone: form.phone, otp })
      login(data)
      navigate('/')
    } catch (err) {
      setError(err.response?.data?.detail || 'کد نامعتبر است')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="auth-container">
      <div className="auth-card">
        <h1>ثبت‌نام</h1>
        <p className="subtitle">ایجاد حساب جدید</p>

        {error && (
          <div style={{ background: '#fee2e2', color: '#991b1b', padding: '0.75rem', borderRadius: 8, marginBottom: '1rem', fontSize: '0.9rem' }}>
            {error}
          </div>
        )}

        {step === 1 ? (
          <form onSubmit={requestOtp}>
            <div className="form-group">
              <label>شماره تلفن</label>
              <input className="form-control" name="phone" value={form.phone} onChange={handleChange} required />
            </div>
            <div className="form-group">
              <label>نام کاربری</label>
              <input className="form-control" name="username" value={form.username} onChange={handleChange} required />
            </div>
            <div className="form-group">
              <label>رمز عبور</label>
              <input className="form-control" type="password" name="password" value={form.password} onChange={handleChange} required />
            </div>
            <button className="btn btn-primary w-full" disabled={loading}>
              {loading ? 'در حال ارسال...' : 'ادامه'}
            </button>
          </form>
        ) : (
          <form onSubmit={verifyOtp}>
            <div className="form-group">
              <label>کد تأیید ارسال‌شده</label>
              <input className="form-control" value={otp} onChange={(e) => setOtp(e.target.value)} required />
              {testOtp && <small style={{ color: '#059669' }}>کد تست: {testOtp}</small>}
            </div>
            <button className="btn btn-primary w-full" disabled={loading}>تأیید و ثبت‌نام</button>
          </form>
        )}

        <p className="text-center mt-2" style={{ fontSize: '0.9rem', color: '#6b7280' }}>
          قبلاً ثبت‌نام کرده‌اید؟ <Link to="/login" style={{ color: '#10b981' }}>ورود</Link>
        </p>
      </div>
    </div>
  )
}
