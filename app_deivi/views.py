from django.shortcuts import render
from django.http import HttpResponse
def fnDeivi(request):
    htmlDeivi = """ <!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PixelPulse - Tu Portal de Videojuegos</title>
    <!-- Estilos CSS integrados -->
    <style>
        :root {
            --bg-color: #0f172a;
            --card-bg: #1e293b;
            --accent-color: #10b981;
            --accent-hover: #059669;
            --text-color: #f8fafc;
            --text-muted: #94a3b8;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-color);
            line-height: 1.6;
        }

        /* Cabecera y Navegación */
        header {
            background-color: rgba(15, 23, 42, 0.9);
            position: sticky;
            top: 0;
            z-index: 100;
            border-bottom: 1px solid #334155;
            backdrop-filter: blur(10px);
        }

        .nav-container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 1rem 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .logo {
            font-size: 1.5rem;
            font-weight: bold;
            color: var(--accent-color);
            text-decoration: none;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .nav-links {
            display: flex;
            gap: 1.5rem;
            list-style: none;
        }

        .nav-links a {
            color: var(--text-muted);
            text-decoration: none;
            transition: color 0.3s;
        }

        .nav-links a:hover, .nav-links a.active {
            color: var(--accent-color);
        }

        /* Sección Hero */
        .hero {
            max-width: 1200px;
            margin: 2rem auto;
            padding: 0 2rem;
            text-align: center;
            padding: 4rem 2rem;
            background: linear-gradient(to right, #1e293b, #0f172a);
            border-radius: 1rem;
            border: 1px solid #334155;
        }

        .hero h1 {
            font-size: 3rem;
            margin-bottom: 1rem;
            color: var(--text-color);
        }

        .hero h1 span {
            color: var(--accent-color);
        }

        .hero p {
            font-size: 1.2rem;
            color: var(--text-muted);
            margin-bottom: 2rem;
            max-width: 600px;
            margin-left: auto;
            margin-right: auto;
        }

        .btn {
            background-color: var(--accent-color);
            color: white;
            border: none;
            padding: 0.75rem 1.5rem;
            font-size: 1rem;
            font-weight: bold;
            border-radius: 0.5rem;
            cursor: pointer;
            transition: background-color 0.3s, transform 0.2s;
        }

        .btn:hover {
            background-color: var(--accent-hover);
            transform: translateY(-2px);
        }

        /* Contenedor Principal y Filtros */
        .main-container {
            max-width: 1200px;
            margin: 3rem auto;
            padding: 0 2rem;
        }

        .section-title {
            font-size: 2rem;
            margin-bottom: 1.5rem;
            border-left: 4px solid var(--accent-color);
            padding-left: 0.75rem;
        }

        .filters {
            display: flex;
            gap: 1rem;
            margin-bottom: 2rem;
            flex-wrap: wrap;
        }

        .filter-btn {
            background-color: var(--card-bg);
            color: var(--text-muted);
            border: 1px solid #334155;
            padding: 0.5rem 1rem;
            border-radius: 2rem;
            cursor: pointer;
            transition: all 0.3s;
        }

        .filter-btn:hover, .filter-btn.active {
            background-color: var(--accent-color);
            color: white;
            border-color: var(--accent-color);
        }

        /* Cuadrícula de Juegos */
        .games-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
            gap: 2rem;
        }

        .game-card {
            background-color: var(--card-bg);
            border-radius: 0.75rem;
            overflow: hidden;
            border: 1px solid #334155;
            transition: transform 0.3s, box-shadow 0.3s;
        }

        .game-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.3);
        }

        .game-img {
            width: 100%;
            height: 160px;
            object-fit: cover;
            background-color: #334155;
            display: flex;
            align-items: center;
            justify-content: center;
            color: var(--text-muted);
            font-size: 0.9rem;
        }

        .game-content {
            padding: 1.5rem;
        }

        .game-tag {
            display: inline-block;
            font-size: 0.75rem;
            text-transform: uppercase;
            background-color: rgba(16, 185, 129, 0.1);
            color: var(--accent-color);
            padding: 0.25rem 0.5rem;
            border-radius: 0.25rem;
            margin-bottom: 0.5rem;
            font-weight: bold;
        }

        .game-title {
            font-size: 1.25rem;
            margin-bottom: 0.5rem;
        }

        .game-desc {
            font-size: 0.9rem;
            color: var(--text-muted);
            margin-bottom: 1rem;
        }

        .game-footer {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-top: 1px solid #334155;
            padding-top: 1rem;
        }

        .game-price {
            font-weight: bold;
            font-size: 1.1rem;
            color: var(--accent-color);
        }

        .cart-btn {
            background: none;
            border: 1px solid var(--accent-color);
            color: var(--accent-color);
            padding: 0.4rem 0.8rem;
            border-radius: 0.4rem;
            cursor: pointer;
            transition: background 0.3s, color 0.3s;
        }

        .cart-btn:hover {
            background-color: var(--accent-color);
            color: white;
        }

        /* Pie de página */
        footer {
            background-color: #0b1120;
            border-top: 1px solid #334155;
            text-align: center;
            padding: 2rem;
            margin-top: 4rem;
            color: var(--text-muted);
            font-size: 0.9rem;
        }

        /* Notificación emergente (Toast) */
        .toast {
            position: fixed;
            bottom: 20px;
            right: 20px;
            background-color: var(--accent-color);
            color: white;
            padding: 1rem 1.5rem;
            border-radius: 0.5rem;
            box-shadow: 0 4px 12px rgba(0,0,0,0.3);
            transform: translateY(150%);
            transition: transform 0.3s ease-in-out;
            z-index: 1000;
        }

        .toast.show {
            transform: translateY(0);
        }
    </style>
</head>
<body>

    <!-- Cabecera -->
    <header>
        <div class="nav-container">
            <a href="#" class="logo">⚡ PixelPulse</a>
            <ul class="nav-links">
                <li><a href="#" class="active">Inicio</a></li>
                <li><a href="#catalogo">Juegos</a></li>
                <li><a href="#" id="cart-link">Carrito (<span id="cart-count">0</span>)</a></li>
            </ul>
        </div>
    </header>

    <!-- Sección Hero -->
    <section class="hero">
        <h1>Descubre tu próxima <span>aventura épica</span></h1>
        <p>Explora nuestra selección de los mejores videojuegos del momento al mejor precio. ¡Instántaneo y seguro!</p>
        <button class="btn" onclick="explorarJuegos()">Ver Catálogo</button>
    </section>

    <!-- Contenido Principal -->
    <main class="main-container" id="catalogo">
        <h2 class="section-title">Catálogo Destacado</h2>
        
        <!-- Filtros -->
        <div class="filters">
            <button class="filter-btn active" onclick="filtrarJuegos('todos', this)">Todos</button>
            <button class="filter-btn" onclick="filtrarJuegos('Acción', this)">Acción</button>
            <button class="filter-btn" onclick="filtrarJuegos('RPG', this)">RPG</button>
            <button class="filter-btn" onclick="filtrarJuegos('Indie', this)">Indie</button>
        </div>

        <!-- Cuadrícula Dinámica de Juegos -->
        <div class="games-grid" id="gamesGrid">
            <!-- Los juegos se cargarán mediante JavaScript -->
        </div>
    </main>

    <!-- Pie de página -->
    <footer>
        <p>&copy; 2026 PixelPulse. Todos los derechos reservados. Diseñado con HTML, CSS y JS.</p>
    </footer>

    <!-- Notificación emergente -->
    <div class="toast" id="toast">¡Juego añadido al carrito!</div>

    <!-- Código JavaScript integrado -->
    <script>
        // Base de datos simulada de videojuegos
        const juegos = [
            { id: 1, titulo: "Cyber Odyssey", categoria: "Acción", precio: "$59.99", desc: "Un RPG de acción futurista en un mundo abierto cibernético.", imagen: "Cyberpunk / Acción" },
            { id: 2, titulo: "Shadow Legends", categoria: "RPG", precio: "$49.99", desc: "Adéntrate en calabozos oscuros y derrota a criaturas ancestrales.", imagen: "Fantasía / RPG" },
            { id: 3, titulo: "Pixel Knight", categoria: "Indie", precio: "$14.99", desc: "Aventura plataformera retro con mecánicas modernas y fluidas.", imagen: "Retro / Indie" },
            { id: 4, titulo: "Galaxy Strike", categoria: "Acción", precio: "$39.99", desc: "Combates espaciales multijugador a escala galáctica.", imagen: "Espacio / Acción" },
            { id: 5, titulo: "Chronos Gate", categoria: "RPG", precio: "$54.99", desc: "Manipula el tiempo para resolver acertijos y cambiar el destino.", imagen: "Misterio / RPG" },
            { id: 6, titulo: "Neon Drift", categoria: "Indie", precio: "$19.99", desc: "Carreras arcade con estética synthwave y música electrizante.", imagen: "Arcade / Indie" }
        ];

        let carritoCount = 0;

        // Función para renderizar los juegos en la página
        function mostrarJuegos(listaJuegos) {
            const grid = document.getElementById('gamesGrid');
            grid.innerHTML = '';

            listaJuegos.forEach(juego => {
                const card = document.createElement('div');
                card.className = 'game-card';
                card.innerHTML = `
                    <div class="game-img">[ Imagen: ${juego.imagen} ]</div>
                    <div class="game-content">
                        <span class="game-tag">${juego.categoria}</span>
                        <h3 class="game-title">${juego.titulo}</h3>
                        <p class="game-desc">${juego.desc}</p>
                        <div class="game-footer">
                            <span class="game-price">${juego.precio}</span>
                            <button class="cart-btn" onclick="agregarAlCarrito('${juego.titulo}')">Comprar</button>
                        </div>
                    </div>
                `;
                grid.appendChild(card);
            });
        }

        // Función de filtrado por categoría
        function filtrarJuegos(categoria, botonElemento) {
            // Manejar clases activas de los botones de filtro
            document.querySelectorAll('.filter-btn').forEach(btn => btn.classList.remove('active'));
            botonElemento.classList.add('active');

            if (categoria === 'todos') {
                mostrarJuegos(juegos);
            } else {
                const filtrados = juegos.filter(j => j.categoria === categoria);
                mostrarJuegos(filtrados);
            }
        }

        // Funcionalidad del carrito y notificación toast
        function agregarAlCarrito(nombreJuego) {
            carritoCount++;
            document.getElementById('cart-count').textContent = carritoCount;
            
            const toast = document.getElementById('toast');
            toast.textContent = `¡"${nombreJuego}" fue añadido al carrito!`;
            toast.classList.add('show');

            setTimeout(() => {
                toast.classList.remove('show');
            }, 3000);
        }

        // Desplazamiento suave al hacer clic en el botón principal
        function explorarJuegos() {
            document.getElementById('catalogo').scrollIntoView({ behavior: 'smooth' });
        }

        // Cargar los juegos por defecto al iniciar la página
        window.onload = function() {
            mostrarJuegos(juegos);
        };
    </script>
</body>
</html> """
    return HttpResponse(htmlDeivi)

def fn_deivi(request):
    return render(request, 'main_deivi.html')