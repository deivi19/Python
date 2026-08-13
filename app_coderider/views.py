from django.shortcuts import render, redirect
from django.http import HttpResponse
from . models import Convocatoria
def fnRiderMultilinea(request):
    htmlRiderMultilinea = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WaySmart - Presentación del Proyecto | Logística Inteligente</title>
    
    <!-- CSS INCORPORADO DIRECTAMENTE -->
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        :root {
            --bg-app: #f8fafc;
            --bg-card: #ffffff;
            --border-color: #e2e8f0;
            --border-hover: #cbd5e1;
            --text-primary: #0f172a;
            --text-secondary: #64748b;
            --accent-blue: #2563eb;
            --accent-blue-hover: #1d4ed8;
            --accent-glow: rgba(37, 99, 235, 0.15);
            --success-green: #059669;
            --radius-md: 16px;
            --radius-sm: 10px;
            --transition: all 0.3s ease;
            --shadow-subtle: 0 10px 25px -5px rgba(0, 0, 0, 0.05), 0 8px 10px -6px rgba(0, 0, 0, 0.05);
        }

        * { margin: 0; padding: 0; box-sizing: border-box; scroll-behavior: smooth; }

        body {
            background-color: var(--bg-app);
            color: var(--text-primary);
            font-family: 'Plus Jakarta Sans', sans-serif;
            -webkit-font-smoothing: antialiased;
            overflow-x: hidden;
        }

        .presentation-layout {
            max-width: 1300px;
            margin: 0 auto;
            padding: 0 24px;
        }

        /* --- HEADER --- */
        .header {
            height: 80px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            position: sticky;
            top: 0;
            z-index: 1000;
            background: rgba(248, 250, 252, 0.9);
            backdrop-filter: blur(12px);
            border-bottom: 1px solid var(--border-color);
        }

        .brand h1 { font-size: 1.5rem; font-weight: 800; color: var(--text-primary); letter-spacing: -0.5px; }
        .brand h1 span { color: var(--accent-blue); }
        .badge { background: rgba(37, 99, 235, 0.08); color: var(--accent-blue); font-size: 0.7rem; font-weight: 700; padding: 4px 10px; border-radius: 20px; margin-left: 10px; border: 1px solid rgba(37, 99, 235, 0.2); text-transform: uppercase; }

        .nav-menu { display: flex; gap: 28px; }
        .nav-link { color: var(--text-secondary); text-decoration: none; font-size: 0.95rem; font-weight: 500; transition: var(--transition); }
        .nav-link:hover, .nav-link.active { color: var(--accent-blue); font-weight: 600; }

        /* --- SECTIONS --- */
        .section {
            padding: 90px 0;
            border-bottom: 1px solid var(--border-color);
        }

        .section-header {
            text-align: center;
            max-width: 650px;
            margin: 0 auto 50px auto;
        }

        .section-header h3 { font-size: 2.2rem; font-weight: 800; color: var(--text-primary); margin-bottom: 12px; letter-spacing: -0.5px; }
        .section-header p { color: var(--text-secondary); font-size: 1.05rem; line-height: 1.6; }

        /* --- HERO SECTION --- */
        .hero-section {
            display: grid;
            grid-template-columns: 1.2fr 1fr;
            gap: 50px;
            align-items: center;
            min-height: calc(100vh - 80px);
            padding: 40px 0;
        }

        .eyebrow { color: var(--accent-blue); font-weight: 700; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.8px; display: block; margin-bottom: 12px; }
        .hero-text h2 { font-size: 2.8rem; font-weight: 800; line-height: 1.2; color: var(--text-primary); margin-bottom: 20px; letter-spacing: -1px; }
        .hero-text p { color: var(--text-secondary); font-size: 1.12rem; line-height: 1.7; margin-bottom: 30px; }

        .cta-group { display: flex; gap: 16px; }

        .btn { padding: 14px 26px; border-radius: var(--radius-sm); font-weight: 700; font-size: 0.95rem; cursor: pointer; border: none; transition: var(--transition); text-decoration: none; display: inline-flex; align-items: center; justify-content: center; }
        .btn.primary { background: var(--accent-blue); color: #fff; box-shadow: 0 4px 14px var(--accent-glow); }
        .btn.primary:hover { background: var(--accent-blue-hover); transform: translateY(-2px); box-shadow: 0 6px 20px var(--accent-glow); }
        .btn.secondary { background: #fff; color: var(--text-primary); border: 1px solid var(--border-color); box-shadow: 0 2px 5px rgba(0,0,0,0.02); }
        .btn.secondary:hover { background: #f1f5f9; border-color: var(--border-hover); }

        /* Hero Clean Dashboard Mockup */
        .preview-card-clean {
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            box-shadow: var(--shadow-subtle);
            overflow: hidden;
        }

        .preview-header {
            background: #f8fafc;
            padding: 14px 20px;
            border-bottom: 1px solid var(--border-color);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }
        .dot.red { background: #ef4444; }
        .dot.yellow { background: #f59e0b; }
        .dot.green { background: #10b981; }
        .preview-title { font-size: 0.85rem; font-weight: 600; color: var(--text-secondary); margin-left: 10px; }

        .preview-body { padding: 30px; display: flex; flex-direction: column; gap: 20px; }
        .metric-row { display: flex; justify-content: space-between; align-items: center; padding-bottom: 15px; border-bottom: 1px solid #f1f5f9; }
        .metric-row:last-child { border-bottom: none; padding-bottom: 0; }
        .metric-row .label { color: var(--text-secondary); font-size: 0.95rem; font-weight: 500; }
        .metric-row .value { font-weight: 700; font-size: 1rem; color: var(--text-primary); }
        .metric-row .value.highlight { color: var(--accent-blue); }
        .metric-row .value.success { color: var(--success-green); }

        /* --- CARDS GRID --- */
        .cards-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 24px; }
        .card {
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            padding: 35px 30px;
            transition: var(--transition);
            box-shadow: var(--shadow-subtle);
        }
        .card:hover { border-color: var(--accent-blue); transform: translateY(-4px); box-shadow: 0 15px 30px -5px rgba(37, 99, 235, 0.08); }
        .card-icon { font-size: 2.2rem; margin-bottom: 20px; }
        .card h4 { font-size: 1.25rem; font-weight: 700; color: var(--text-primary); margin-bottom: 12px; }
        .card p { color: var(--text-secondary); line-height: 1.6; font-size: 0.95rem; }

        /* --- SOLUCIÓN --- */
        .solution-grid { display: grid; grid-template-columns: 1.3fr 1fr; gap: 40px; align-items: center; }
        .feature-list { list-style: none; display: flex; flex-direction: column; gap: 20px; }
        .feature-list li { display: flex; gap: 16px; align-items: flex-start; }
        .check { background: rgba(37, 99, 235, 0.1); color: var(--accent-blue); width: 28px; height: 28px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; flex-shrink: 0; border: 1px solid rgba(37, 99, 235, 0.2); }
        .feature-list strong { color: var(--text-primary); font-size: 1.05rem; display: block; margin-bottom: 4px; }
        .feature-list p { color: var(--text-secondary); font-size: 0.95rem; line-height: 1.5; }

        .solution-metrics { display: flex; flex-direction: column; gap: 20px; }
        .metric-box { background: var(--bg-card); border: 1px solid var(--border-color); padding: 30px; border-radius: var(--radius-md); text-align: center; box-shadow: var(--shadow-subtle); }
        .metric-num { font-size: 2.8rem; font-weight: 800; color: var(--accent-blue); display: block; margin-bottom: 8px; }
        .metric-desc { color: var(--text-secondary); font-size: 0.9rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; }

        /* --- TECNOLOGÍA --- */
        .tech-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 24px; }
        .tech-card { background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 30px; box-shadow: var(--shadow-subtle); position: relative; }
        .tech-tag { position: absolute; top: 30px; right: 30px; background: #f1f5f9; color: var(--text-secondary); font-size: 0.75rem; font-weight: 700; padding: 4px 10px; border-radius: 6px; text-transform: uppercase; }
        .tech-card h4 { font-size: 1.2rem; font-weight: 700; color: var(--text-primary); margin: 12px 0 8px 0; }
        .tech-card p { color: var(--text-secondary); line-height: 1.6; font-size: 0.95rem; }

        /* --- MAPA DEMO --- */
        .demo-container {
            display: grid;
            grid-template-columns: 1fr 320px;
            gap: 24px;
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            padding: 24px;
            box-shadow: var(--shadow-subtle);
        }
        .demo-map { width: 100%; height: 420px; border-radius: var(--radius-sm); border: 1px solid var(--border-color); }
        .demo-control-panel { background: #f8fafc; border: 1px solid var(--border-color); border-radius: var(--radius-sm); padding: 24px; display: flex; flex-direction: column; justify-content: center; }
        .demo-control-panel h4 { color: var(--text-primary); margin-bottom: 15px; font-size: 1.1rem; border-bottom: 1px solid var(--border-color); padding-bottom: 10px; }
        .demo-control-panel p { color: var(--text-secondary); font-size: 0.9rem; margin-bottom: 10px; line-height: 1.5; }

        /* --- EQUIPO --- */
        .team-card {
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            padding: 40px;
            display: flex;
            gap: 30px;
            align-items: center;
            max-width: 750px;
            margin: 0 auto;
            box-shadow: var(--shadow-subtle);
        }
        .avatar-large { width: 76px; height: 76px; border-radius: 50%; background: linear-gradient(135deg, var(--accent-blue), #1e40af); color: #fff; display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 1.6rem; flex-shrink: 0; box-shadow: 0 4px 15px rgba(37, 99, 235, 0.3); }
        .team-info h4 { font-size: 1.4rem; font-weight: 800; color: var(--text-primary); margin-bottom: 4px; }
        .team-info .role { color: var(--accent-blue); font-weight: 600; font-size: 0.9rem; display: block; margin-bottom: 10px; }
        .team-info p { color: var(--text-secondary); font-size: 0.95rem; line-height: 1.6; }

        /* --- FOOTER --- */
        .footer {
            padding: 40px 0;
            display: flex;
            justify-content: space-between;
            align-items: center;
            color: var(--text-secondary);
            font-size: 0.9rem;
        }
        .footer-links { display: flex; gap: 24px; }
        .footer-links a { color: var(--text-secondary); text-decoration: none; transition: var(--transition); }
        .footer-links a:hover { color: var(--accent-blue); }

        /* --- TOASTS --- */
        .toast-container { position: fixed; bottom: 24px; right: 24px; display: flex; flex-direction: column; gap: 10px; z-index: 9999; }
        .toast { background: #ffffff; color: var(--text-primary); padding: 14px 20px; border-radius: var(--radius-sm); border: 1px solid var(--border-color); box-shadow: var(--shadow-subtle); font-size: 0.9rem; display: flex; align-items: center; gap: 12px; animation: slideIn 0.35s ease forwards; }

        @keyframes slideIn {
            from { transform: translateX(100%); opacity: 0; }
            to { transform: translateX(0); opacity: 1; }
        }

        @media (max-width: 1024px) {
            .hero-section, .solution-grid, .demo-container { grid-template-columns: 1fr; }
            .nav-menu { display: none; }
        }
    </style>
    
    <!-- Leaflet CSS -->
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin=""/>
</head>
<body>
    <div class="presentation-layout">
        
        <!-- HEADER / NAVBAR -->
        <header class="header">
            <div class="brand">
                <h1>Way<span>Smart</span></h1>
                <span class="badge">Pitch Deck</span>
            </div>
            <nav class="nav-menu">
                <a href="#hero" class="nav-link active">Inicio</a>
                <a href="#problem" class="nav-link">El Desafío</a>
                <a href="#solution" class="nav-link">La Solución</a>
                <a href="#tech" class="nav-link">Tecnología</a>
                <a href="#demo" class="nav-link">Demostración</a>
                <a href="#team" class="nav-link">Autor</a>
            </nav>
            <div class="header-cta">
                <a href="#demo" class="btn primary">Ver Mapa en Vivo</a>
            </div>
        </header>

        <!-- MAIN CONTENT CONTAINER -->
        <main class="main-content">
            
            <!-- 1. HERO SECTION -->
            <section id="hero" class="section hero-section">
                <div class="hero-text">
                    <span class="eyebrow">Innovación en Logística Urbana</span>
                    <h2>Optimización Inteligente de Rutas para el Futuro de las Entregas</h2>
                    <p>WaySmart transforma la distribución urbana mediante algoritmos predictivos que reducen tiempos de tránsito, ahorran combustible y disminuyen drásticamente las emisiones contaminantes.</p>
                    <div class="cta-group">
                        <a href="#demo" class="btn primary"><span>📍 Probar Demostración</span></a>
                        <a href="#solution" class="btn secondary">Explorar Solución</a>
                    </div>
                </div>
                <div class="hero-visual">
                    <div class="preview-card-clean">
                        <div class="preview-header">
                            <span class="dot red"></span>
                            <span class="dot yellow"></span>
                            <span class="dot green"></span>
                            <span class="preview-title">WaySmart Dashboard v1.0</span>
                        </div>
                        <div class="preview-body">
                            <div class="metric-row">
                                <span class="label">Eficiencia de Flota</span>
                                <span class="value highlight">+35% Óptimo</span>
                            </div>
                            <div class="metric-row">
                                <span class="label">Estado del Tráfico</span>
                                <span class="value success">Fluido / Monitoreado</span>
                            </div>
                            <div class="metric-row">
                                <span class="label">Algoritmo Activo</span>
                                <span class="value">Dijkstra + IA Heurística</span>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            <!-- 2. EL PROBLEMA -->
            <section id="problem" class="section">
                <div class="section-header">
                    <h3>El Desafío Logístico Actual</h3>
                    <p>Las empresas de última milla enfrentan retos críticos que afectan su rentabilidad y el medio ambiente.</p>
                </div>
                <div class="cards-grid">
                    <div class="card">
                        <div class="card-icon">⏳</div>
                        <h4>Tiempos Impredecibles</h4>
                        <p>Congestión vial imprevista que genera retrasos constantes y afecta directamente la experiencia del cliente final.</p>
                    </div>
                    <div class="card">
                        <div class="card-icon">📉</div>
                        <h4>Costos Operativos Altos</h4>
                        <p>Desperdicio masivo de combustible debido a la planificación manual y rutas estáticas desactualizadas.</p>
                    </div>
                    <div class="card">
                        <div class="card-icon">🌱</div>
                        <h4>Impacto Ecológico</h4>
                        <p>Elevadas emisiones de dióxido de carbono que incrementan la huella ambiental de las flotas urbanas.</p>
                    </div>
                </div>
            </section>

            <!-- 3. LA SOLUCIÓN -->
            <section id="solution" class="section">
                <div class="section-header">
                    <h3>La Propuesta WaySmart</h3>
                    <p>Un sistema inteligente que integra datos geográficos y predicción de tráfico en tiempo real.</p>
                </div>
                <div class="solution-grid">
                    <div class="solution-info">
                        <ul class="feature-list">
                            <li>
                                <span class="check">✓</span>
                                <div>
                                    <strong>Cálculo Dinámico de Trayectorias</strong>
                                    <p>Generación automática de rutas alternativas cuando se detectan incidentes en las vías.</p>
                                </div>
                            </li>
                            <li>
                                <span class="check">✓</span>
                                <div>
                                    <strong>Análisis Predictivo de Tráfico</strong>
                                    <p>Anticipación a los puntos de congestión mediante modelos heurísticos avanzados.</p>
                                </div>
                            </li>
                            <li>
                                <span class="check">✓</span>
                                <div>
                                    <strong>Reportes de Sostenibilidad</strong>
                                    <p>Métricas claras sobre el ahorro operativo y la reducción de la huella de carbono.</p>
                                </div>
                            </li>
                        </ul>
                    </div>
                    <div class="solution-metrics">
                        <div class="metric-box">
                            <span class="metric-num">35%</span>
                            <span class="metric-desc">Menor Tiempo de Entrega</span>
                        </div>
                        <div class="metric-box">
                            <span class="metric-num">99.8%</span>
                            <span class="metric-desc">Confiabilidad del Sistema</span>
                        </div>
                    </div>
                </div>
            </section>

            <!-- 4. TECNOLOGÍA -->
            <section id="tech" class="section">
                <div class="section-header">
                    <h3>Arquitectura y Herramientas</h3>
                    <p>Desarrollado bajo las mejores prácticas de la ingeniería de software moderna.</p>
                </div>
                <div class="tech-grid">
                    <div class="tech-card">
                        <div class="tech-tag">Frontend</div>
                        <h4>Interfaz de Usuario</h4>
                        <p>Diseño responsivo y limpio construido con HTML5, CSS3 Avanzado y JavaScript optimizado para máxima fluidez.</p>
                    </div>
                    <div class="tech-card">
                        <div class="tech-tag">Mapeo GIS</div>
                        <h4>Geolocalización</h4>
                        <p>Integración con Leaflet.js y OpenStreetMap para visualización vectorial de nodos y puntos de entrega.</p>
                    </div>
                    <div class="tech-card">
                        <div class="tech-tag">Lógica</div>
                        <h4>Algoritmos de Enrutamiento</h4>
                        <p>Procesamiento eficiente de datos logísticos y gestión de estados para flotas de distribución.</p>
                    </div>
                </div>
            </section>

            <!-- 5. MAPA DEMO -->
            <section id="demo" class="section demo-section">
                <div class="section-header">
                    <h3>Demostración Interactiva</h3>
                    <p>Visualización en tiempo real del mapa operativo y nodos logísticos activos.</p>
                </div>
                <div class="demo-container">
                    <div id="leaflet-map" class="demo-map"></div>
                    <div class="demo-control-panel">
                        <h4>Panel de Control</h4>
                        <p><b>Estado:</b> Sistema Operativo</p>
                        <p><b>Modo:</b> Simulación Urbana Activa</p>
                        <button class="btn primary" id="btn-recenter" style="width: 100%; margin-top: 20px;">Centrar en Mi Ubicación</button>
                    </div>
                </div>
            </section>

            <!-- 6. EQUIPO / AUTOR -->
            <section id="team" class="section">
                <div class="section-header">
                    <h3>Desarrollo del Proyecto</h3>
                    <p>Iniciativa tecnológica orientada a resolver problemas reales de distribución.</p>
                </div>
                <div class="team-card">
                    <div class="avatar-large">DP</div>
                    <div class="team-info">
                        <h4>Deivi Pérez</h4>
                        <span class="role">Desarrollador Principal & Arquitecto de Software</span>
                        <p>Estudiante de Análisis y Desarrollo de Software. Apasionado por la creación de soluciones digitales eficientes, la optimización web y la aplicación de tecnologías inteligentes.</p>
                    </div>
                </div>
            </section>

        </main>

        <!-- FOOTER -->
        <footer class="footer">
            <p>&copy; 2026 WaySmart. Todos los derechos reservados.</p>
            <div class="footer-links">
                <a href="#hero">Inicio</a>
                <a href="#problem">Desafío</a>
                <a href="#solution">Solución</a>
                <a href="#demo">Demo</a>
            </div>
        </footer>

    </div>

    <!-- TOAST CONTAINER -->
    <div id="toast-container" class="toast-container"></div>

    <!-- Leaflet JS -->
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>
    
    <!-- JAVASCRIPT INCORPORADO DIRECTAMENTE -->
    <script>
        document.addEventListener('DOMContentLoaded', () => {

            // 1. SISTEMA DE NOTIFICACIONES TOAST
            function showToast(message) {
                const container = document.getElementById('toast-container');
                if(!container) return;
                const toast = document.createElement('div');
                toast.className = 'toast';
                toast.innerHTML = `<span style="color: #2563eb; font-weight: bold;">⚡</span> <span>${message}</span>`;
                container.appendChild(toast);
                
                setTimeout(() => {
                    toast.style.animation = 'slideIn 0.35s reverse forwards';
                    setTimeout(() => toast.remove(), 350);
                }, 3500);
            }

            // 2. MAPA LEAFLET EN MODO CLARO
            let demoMap = null;

            function initDemoMap(lat = 2.4419, lon = -76.6063) {
                const mapContainer = document.getElementById('leaflet-map');
                if(!mapContainer) return;

                if(demoMap) {
                    demoMap.setView([lat, lon], 14);
                    return;
                }

                demoMap = L.map('leaflet-map').setView([lat, lon], 14);

                // Capa estándar limpia en modo claro
                L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
                    maxZoom: 19,
                    attribution: '&copy; WaySmart Project'
                }).addTo(demoMap);

                L.marker([lat, lon]).addTo(demoMap)
                    .bindPopup("<b>Centro Operativo WaySmart</b><br>Nodo principal de distribución.")
                    .openPopup();

                const demoNodes = [
                    { name: "Nodo Norte - Sector Comercial", coords: [lat + 0.006, lon + 0.005] },
                    { name: "Nodo Sur - Bodega Exprés", coords: [lat - 0.005, lon - 0.006] }
                ];

                demoNodes.forEach(node => {
                    L.circleMarker(node.coords, {
                        radius: 8,
                        color: '#2563eb',
                        fillColor: '#3b82f6',
                        fillOpacity: 0.8
                    }).addTo(demoMap).bindPopup(`<b>${node.name}</b><br>Estado: En Ruta`);
                });
            }

            if (navigator.geolocation) {
                navigator.geolocation.getCurrentPosition(
                    (position) => {
                        initDemoMap(position.coords.latitude, position.coords.longitude);
                        showToast('Geolocalización sincronizada correctamente.');
                    },
                    () => {
                        initDemoMap(2.4419, -76.6063);
                    },
                    { timeout: 8000 }
                );
            } else {
                initDemoMap(2.4419, -76.6063);
            }

            const btnRecenter = document.getElementById('btn-recenter');
            if(btnRecenter) {
                btnRecenter.addEventListener('click', () => {
                    if(navigator.geolocation) {
                        navigator.geolocation.getCurrentPosition((pos) => {
                            initDemoMap(pos.coords.latitude, pos.coords.longitude);
                            showToast('Mapa centrado en tu posición actual.');
                        });
                    }
                });
            }

            // 3. NAVEGACIÓN ACTIVA AL HACER SCROLL
            const sections = document.querySelectorAll('.section');
            const navLinks = document.querySelectorAll('.nav-menu .nav-link');

            window.addEventListener('scroll', () => {
                let current = '';
                sections.forEach(section => {
                    const sectionTop = section.offsetTop;
                    if(window.scrollY >= (sectionTop - 150)) {
                        current = section.getAttribute('id');
                    }
                });

                navLinks.forEach(link => {
                    link.classList.remove('active');
                    if(link.getAttribute('href') === `#${current}`) {
                        link.classList.add('active');
                    }
                });
            });
        });
    </script>
</body>
</html>
"""
    return HttpResponse(htmlRiderMultilinea)

def fn_coderider(request):
    return render(request, 'main_coderider.html')

def crear_convocatorias(request):
    convocatorias = [
        Convocatoria(
            titulo_capacitacion='Capacitacion en python', duracion='3 meses',
            tipo='online', detalle='Aprende python.'),
        Convocatoria(
            titulo_capacitacion='Capacitacion en Django', duracion='2 meses',
            tipo='Presencial', detalle='Desarrolla aplicaciones con Django.'),
        Convocatoria(
            titulo_capacitacion='Capacitacion en Data Science', 
            duracion='4 meses',tipo='Online', 
            detalle='Explora el mundo de analisis de datos y la ciencia de datos.'),
    ]

    Convocatoria.objects.bulk_create(convocatorias) 
    return HttpResponse("Convocatorias creadas existosamente")

def listar_convocatorias(request):
    convocatorias = Convocatoria.objects.all()
    return render(request, 'convocatorias.html', {'convocatorias': convocatorias})