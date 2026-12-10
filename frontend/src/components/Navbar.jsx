import { Link, useLocation } from 'react-router-dom'
import { useAuth } from '../hooks/useAuth'

export default function Navbar() {
  const { user, logout } = useAuth()
  const location = useLocation()

  return (
    <nav className="navbar">
      <div className="navbar-brand">
        <span>🎫</span> HelpDesk
      </div>
      <div className="navbar-links">
        <Link to="/" className={location.pathname === '/' ? 'active' : ''}>
          تیکت‌ها
        </Link>
        <Link to="/tickets/new" className={location.pathname === '/tickets/new' ? 'active' : ''}>
          تیکت جدید
        </Link>
        <span style={{ color: '#9ca3af', fontSize: '0.85rem' }}>
          {user?.username || 'کاربر'} ({user?.role || '-'})
        </span>
        <button className="btn btn-sm btn-outline" onClick={logout} style={{ color: '#10b981', borderColor: '#10b981' }}>
          خروج
        </button>
      </div>
    </nav>
  )
}
