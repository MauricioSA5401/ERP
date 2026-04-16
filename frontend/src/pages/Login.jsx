import React, { useState, useContext } from 'react';
import { AuthContext } from '../context/AuthContext';
import { useNavigate, Link } from 'react-router-dom';

const Login = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const { loginPopup, loading } = useContext(AuthContext);
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!email || !password) return;
    
    const success = await loginPopup(email, password);
    if (success) {
      navigate('/dashboard');
    }
  };

  return (
    <div style={{ display: 'flex', height: '100vh', justifyContent: 'center', alignItems: 'center' }}>
      <form onSubmit={handleSubmit} className="glass-panel" style={{ width: '400px', padding: '40px', display: 'flex', flexDirection: 'column', gap: '20px' }}>
        <div style={{ textAlign: 'center', marginBottom: '10px' }}>
          <h1 style={{ color: 'var(--text-primary)', fontSize: '28px', marginBottom: '10px' }}>Nexus ERP</h1>
          <p style={{ color: 'var(--text-secondary)', fontSize: '14px' }}>Inicia sesión para controlar tu imperio</p>
        </div>
        
        <div>
          <label style={{ display: 'block', marginBottom: '8px', color: 'var(--text-secondary)', fontSize: '13px', textTransform: 'uppercase', letterSpacing: '1px' }}>Correo Electrónico</label>
          <input 
            type="email" 
            className="input-field" 
            placeholder="maulinkze@gmail.com"
            value={email}
            onChange={e => setEmail(e.target.value)}
          />
        </div>
        
        <div style={{ marginBottom: '10px' }}>
          <label style={{ display: 'block', marginBottom: '8px', color: 'var(--text-secondary)', fontSize: '13px', textTransform: 'uppercase', letterSpacing: '1px' }}>Contraseña</label>
          <input 
            type="password" 
            className="input-field" 
            placeholder="••••••••"
            value={password}
            onChange={e => setPassword(e.target.value)}
          />
        </div>
        
        <button type="submit" className="btn-primary" disabled={loading}>
          {loading ? 'AUTENTICANDO...' : 'ENTRAR AL SISTEMA'}
        </button>

        <div style={{ textAlign: 'center', marginTop: '15px' }}>
          <p style={{ color: 'var(--text-secondary)', fontSize: '13px' }}>
            ¿Nuevo operador? <Link to="/register" style={{ color: 'var(--accent-primary)', textDecoration: 'none' }}>Regístralo aquí</Link>
          </p>
        </div>
      </form>
    </div>
  );
};

export default Login;
