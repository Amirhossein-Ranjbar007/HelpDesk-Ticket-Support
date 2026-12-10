import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import api from '../services/api'
import { useAuth } from '../hooks/useAuth'

export default function Login() {
  const [step, setStep] = useState(1) // 1: phone, 2: otp
  const [phone, setPhone] = useState('')
  const [otp, setOtp] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [testOtp, setTestOtp] = useState('')
  const { login } = useAuth()
  const navigate = useNavigate()

  const requestOtp = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      const { data } = await api.post('/users/login/', { phone })
      setTestOtp(data.otp_for_test || '')
      setStep(2)
    } catch (err) {
      setError(err.response?.data?.detail || 'خطا در ارسال کد')
    } finally {
      setLoading(false)
    }
  }

  const verifyOtp = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      const { data } = await api.post('/users/verify-login/', { phone, otp })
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
        <h1>ورود به سیستم</h1>
        <p className="subtitle">سیستم پشتیبانی تیکت</p>

        {error && (
          <div style={{ background: '#fee2e2', color: '#991b1b', padding: '0.75rem', borderRadius: 8, marginBottom: '1rem', fontSize: '0.9rem' }}>
            {error}
          </div>
        )}

        {step === 1 ? (
          <form onSubmit={requestOtp}>
            <div className="form-group">
              <label>شماره تلفن</label>
              <input
                className="form-control"
                type="tel"
                value={phone}
                onChange={(e) => setPhone(e.target.value)}
                placeholder="09123456789"
                required
              />
            </div>
            <button className="btn btn-primary w-full" disabled={loading}>
              {loading ? 'در حال ارسال...' : 'دریافت کد تأیید'}
            </button>
          </form>
        ) : (
          <form onSubmit={verifyOtp}>
            <div className="form-group">
              <label>کد یکبار مصرف</label>
              <input
                className="form-control"
                type="text"
                value={otp}
                onChange={(e) => setOtp(e.target.value)}
                placeholder="کد ۶ رقمی"
                required
              />
              {testOtp && (
                <small style={{ color: '#059669', display: 'block', marginTop: 4 }}>
                  کد تست: {testOtp}
                </small>
              )}
            </div>
            <button className="btn btn-primary w-full" disabled={loading}>
              {loading ? 'در حال بررسی...' : 'ورود'}
            </button>
            <button type="button" className="btn btn-outline w-full mt-1" onClick={() => setStep(1)}>
              تغییر شماره
            </button>
          </form>
        )}

        <p className="text-center mt-2" style={{ fontSize: '0.9rem', color: '#6b7280' }}>
          حساب ندارید؟ <Link to="/register" style={{ color: '#10b981' }}>ثبت‌نام</Link>
        </p>
      </div>
    </div>
  )
}
