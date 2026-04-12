import React, { useContext } from 'react';
import { AuthContext } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';

const Dashboard = () => {
    const { logout } = useContext(AuthContext);
    const navigate = useNavigate();

    const handleLogout = () => {
        logout();
        navigate('/');
    };

    return (
        <div style={{ padding: '40px', maxWidth: '1200px', margin: '0 auto' }}>
            <div className="glass-panel" style={{ padding: '30px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '30px' }}>
                <h2>Bienvenido Administrador</h2>
                <button onClick={handleLogout} className="btn-primary" style={{ background: 'transparent', border: '1px solid var(--accent-primary)', color: 'var(--accent-primary)', boxShadow: 'none' }}>
                    CERRAR SESIÓN
                </button>
            </div>
            
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '20px' }}>
                <div onClick={() => navigate('/catalogo')} className="glass-panel" style={{ padding: '40px', textAlign: 'center', transition: 'transform 0.3s', cursor: 'pointer' }}>
                    <div style={{ fontSize: '40px', marginBottom: '15px' }}>📦</div>
                    <h3>Catálogo</h3>
                </div>
                <div className="glass-panel" style={{ padding: '40px', textAlign: 'center', transition: 'transform 0.3s', cursor: 'pointer' }}>
                    <div style={{ fontSize: '40px', marginBottom: '15px' }}>🏗️</div>
                    <h3>Bodegas</h3>
                </div>
                <div className="glass-panel" style={{ padding: '40px', textAlign: 'center', transition: 'transform 0.3s', cursor: 'pointer' }}>
                    <div style={{ fontSize: '40px', marginBottom: '15px' }}>👥</div>
                    <h3>Usuarios</h3>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
