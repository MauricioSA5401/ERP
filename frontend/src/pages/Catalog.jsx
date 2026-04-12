import React, { useEffect, useState } from 'react';
import api from '../api';
import { useNavigate } from 'react-router-dom';

const Catalog = () => {
    const navigate = useNavigate();
    const [productos, setProductos] = useState([]);
    const [categorias, setCategorias] = useState([]);
    const [isSidebarOpen, setSidebarOpen] = useState(false);
    
    // Formulario Nuevo Producto
    const [formData, setFormData] = useState({
        sku: '',
        nombre: '',
        descripcion: '',
        precio: 0,
        categoria_id: 1,
        tipo: 'PRODUCTO_TERMINADO',
        unidad_medida: 'PZA'
    });

    const fetchData = async () => {
        try {
            const catRes = await api.get('/categorias/');
            setCategorias(catRes.data);
            const prodRes = await api.get('/productos/');
            setProductos(prodRes.data);
            
            // Auto seleccionar primer categoria
            if (catRes.data.length > 0) {
                setFormData(prev => ({...prev, categoria_id: catRes.data[0].id}));
            }
        } catch (error) {
            console.error("Error al cargar datos", error);
        }
    };

    useEffect(() => {
        fetchData();
    }, []);

    const handleChange = (e) => {
        setFormData({ ...formData, [e.target.name]: e.target.value });
    };

    const handleCreateProduct = async (e) => {
        e.preventDefault();
        try {
            await api.post('/productos/', {
                ...formData,
                precio: parseFloat(formData.precio),
                categoria_id: parseInt(formData.categoria_id)
            });
            alert("Producto / Materia Prima agregada con éxito");
            setSidebarOpen(false);
            fetchData();
        } catch (error) {
            alert("Hubo un error (Quizá el SKU está duplicado): " + (error.response?.data?.detail || ""));
        }
    };

    return (
        <div style={{ padding: '20px', maxWidth: '1400px', margin: '0 auto', height: '100vh', display: 'flex', flexDirection: 'column' }}>
            {/* Cabecera */}
            <div className="glass-panel" style={{ padding: '20px 30px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
                <div style={{ display: 'flex', gap: '20px', alignItems: 'center' }}>
                    <button onClick={() => navigate('/dashboard')} style={{ background: 'none', border: 'none', color: 'var(--text-secondary)', cursor: 'pointer', fontSize: '20px' }}>&larr;</button>
                    <h2>Maestro de Artículos (Catálogo)</h2>
                </div>
                <button onClick={() => setSidebarOpen(!isSidebarOpen)} className="btn-primary">
                    + NUEVO ARTÍCULO
                </button>
            </div>

            {/* Layout Dividido Lateral */}
            <div className="layout-container">
                {/* Cuadricula Principal */}
                <div className="main-content">
                    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: '20px', paddingBottom: '20px' }}>
                        {productos.map(p => (
                            <div key={p.id} className="glass-panel" style={{ padding: '20px', position: 'relative' }}>
                                <span style={{ position: 'absolute', top: '15px', right: '15px', background: p.tipo === 'MATERIA_PRIMA' ? 'rgba(230, 57, 70, 0.2)' : 'rgba(100, 100, 255, 0.2)', padding: '5px 10px', borderRadius: '5px', fontSize: '11px', fontWeight: 'bold', color: p.tipo === 'MATERIA_PRIMA' ? 'var(--accent-primary)' : '#8bb3ff' }}>
                                    {p.tipo.replace('_', ' ')}
                                </span>
                                <h3 style={{ marginBottom: '5px', paddingRight: '120px' }}>{p.nombre}</h3>
                                <p style={{ color: 'var(--text-secondary)', fontSize: '12px', marginBottom: '15px' }}>SKU: {p.sku}</p>
                                <div style={{ display: 'flex', justifyContent: 'space-between', borderTop: '1px solid var(--border-color)', paddingTop: '15px' }}>
                                    <span style={{ fontSize: '18px', fontWeight: 'bold' }}>${p.precio}</span>
                                    <span style={{ color: 'var(--text-secondary)' }}>UoM: {p.unidad_medida}</span>
                                </div>
                            </div>
                        ))}
                        {productos.length === 0 && (
                            <div style={{ gridColumn: '1 / -1', textAlign: 'center', padding: '50px', color: 'var(--text-secondary)' }}>
                                No existen productos. Presiona + NUEVO ARTICULO MÁGICO.
                            </div>
                        )}
                    </div>
                </div>

                {/* Sidebar Push */}
                <div className={`glass-panel sidebar-form ${isSidebarOpen ? 'open' : ''}`} style={{ display: 'flex', flexDirection: 'column', gap: '15px', padding: isSidebarOpen ? '25px' : '0' }}>
                    <h3 style={{ borderBottom: '1px solid var(--border-color)', paddingBottom: '15px', marginBottom: '5px' }}>Alta de Alta en Catálogo</h3>
                    <form onSubmit={handleCreateProduct} style={{ display: 'flex', flexDirection: 'column', gap: '15px', overflowY: 'auto' }}>
                        
                        <div>
                            <label style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>Naturaleza del Artículo</label>
                            <select name="tipo" className="input-field" value={formData.tipo} onChange={handleChange}>
                                <option value="PRODUCTO_TERMINADO">PRENDA TERMINADA</option>
                                <option value="MATERIA_PRIMA">MATERIA PRIMA / INSUMO</option>
                            </select>
                        </div>

                        <div>
                           <label style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>Categoría (Obligatorio)</label>
                            <select name="categoria_id" className="input-field" value={formData.categoria_id} onChange={handleChange}>
                                {categorias.map(c => <option key={c.id} value={c.id}>{c.nombre}</option>)}
                            </select>
                        </div>

                        <div>
                            <label style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>SKU (Código Único Alfa-Numérico)</label>
                            <input name="sku" type="text" className="input-field" required value={formData.sku} onChange={handleChange} />
                        </div>

                        <div>
                            <label style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>Nombre Comercial</label>
                            <input name="nombre" type="text" className="input-field" required value={formData.nombre} onChange={handleChange} />
                        </div>

                        <div>
                            <label style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>Precio Base ($)</label>
                            <input name="precio" type="number" step="0.01" className="input-field" value={formData.precio} onChange={handleChange} />
                        </div>

                        <div>
                            <label style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>Unidad de Medida</label>
                            <select name="unidad_medida" className="input-field" value={formData.unidad_medida} onChange={handleChange}>
                                <option value="PZA">PIEZAS (Indumentaria)</option>
                                <option value="MTR">METROS (Telas)</option>
                                <option value="ROLLO">ROLLOS EMPAQUETADOS</option>
                                <option value="KGS">KILOGRAMOS</option>
                            </select>
                        </div>

                        <div style={{ marginTop: '10px' }}>
                            <button type="submit" className="btn-primary" style={{ width: '100%' }}>GUARDAR PRODUCTO</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    );
};

export default Catalog;
