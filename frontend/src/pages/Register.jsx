import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import api from '../api';

const Register = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleRegister = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      await api.post('/auth/register', { email, password });
      alert("Operador estándar registrado. Ya puedes iniciar sesión con él.");
      navigate('/');
    } catch (error) {
      alert("Problema al registrar: " + (error.response?.data?.detail || "Error fatal"));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ display: 'flex', height: '100vh', justifyContent: 'center', alignItems: 'center' }}>
      <form onSubmit={handleRegister} className="glass-panel" style={{ width: '400px', padding: '40px', display: 'flex', flexDirection: 'column', gap: '15px' }}>
        <div style={{ textAlign: 'center', marginBottom: '10px' }}>
          <h1 style={{ color: 'var(--text-primary)', fontSize: '24px', marginBottom: '5px' }}>Nuevo Operador</h1>
          <p style={{ color: 'var(--text-secondary)', fontSize: '13px' }}>Da de alta a personal del taller o inventario</p>
        </div>
        
        <div>
          <label style={{ display: 'block', marginBottom: '5px', color: 'var(--text-secondary)', fontSize: '12px', textTransform: 'uppercase' }}>Correo Corporativo</label>
          <input 
            type="email" 
            className="input-field" 
            placeholder="costurero@nexus.com"
            value={email}
            onChange={e => setEmail(e.target.value)}
            required
          />
        </div>
        
        <div>
          <label style={{ display: 'block', marginBottom: '5px', color: 'var(--text-secondary)', fontSize: '12px', textTransform: 'uppercase' }}>Contraseña de Seguridad</label>
          <input 
            type="password" 
            className="input-field" 
            placeholder="••••••••"
            value={password}
            onChange={e => setPassword(e.target.value)}
            required
          />
        </div>
        
        <button type="submit" className="btn-primary" disabled={loading} style={{ marginTop: '10px' }}>
          {loading ? 'CREANDO...' : 'REGISTRAR OPERADOR'}
        </button>

        <div style={{ textAlign: 'center', marginTop: '15px' }}>
            <Link to="/" style={{ color: 'var(--accent-primary)', textDecoration: 'none', fontSize: '13px' }}>&larr; Volver al Login</Link>
        </div>
      </form>
    </div>
  );
};

export default Register;
