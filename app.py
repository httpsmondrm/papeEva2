from datetime import datetime
from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

# --- BASES DE DATOS EN MEMORIA ---
productos = [
    {
        "id": 1,
        "nombre": "Cuaderno Profesional Rosa Pastel",
        "precio": 35.00,
        "stock": 40,
        "categoria": "Cuadernos",
    },
    {
        "id": 2,
        "nombre": "Kit de Bolígrafos Aesthetic (Lila/Azul)",
        "precio": 45.00,
        "stock": 25,
        "categoria": "Escritura",
    },
    {
        "id": 3,
        "nombre": "Set de Notas Adhesivas Kawaii",
        "precio": 22.50,
        "stock": 60,
        "categoria": "Papel",
    },
    {
        "id": 4,
        "nombre": "Calculadora Científica Lila",
        "precio": 220.00,
        "stock": 10,
        "categoria": "Tecnología",
    },
    {
        "id": 5,
        "nombre": "Mochila Escolar Degradé Azul-Rosa",
        "precio": 450.00,
        "stock": 8,
        "categoria": "Mochilas",
    },
]

clientes = [
    {
        "id": 1,
        "nombre": "Sofía Martínez",
        "telefono": "5512345678",
        "correo": "sofia@email.com",
    },
    {
        "id": 2,
        "nombre": "Carlos Gómez",
        "telefono": "5587654321",
        "correo": "carlos@email.com",
    },
]

pedidos = []
carrito = []
ultimo_ticket = None
ultimo_mensaje = None

# --- PLANTILLA HTML ESTILO E-COMMERCE (ROSA, LILA, AZUL) ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Papelería ✨ Eva</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        .bg-gradient-custom {
            background: linear-gradient(135deg, #f472b6 0%, #a855f7 50%, #3b82f6 100%);
        }
        .text-gradient {
            background: linear-gradient(135deg, #db2777, #9333ea, #2563eb);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
    </style>
</head>
<body class="bg-slate-50 font-sans min-h-screen text-slate-800">

    <!-- HEADER / NAVEGACIÓN -->
    <header class="bg-gradient-custom text-white shadow-lg">
        <div class="container mx-auto px-6 py-6 flex flex-col md:flex-row justify-between items-center">
            <div class="flex items-center space-x-3 mb-4 md:mb-0">
                <span class="text-4xl">🌸</span>
                <div>
                    <h1 class="text-3xl font-extrabold tracking-wide">Papelería Eva</h1>
                    <p class="text-pink-100 text-sm">Tu tienda escolar y de regalos en línea</p>
                </div>
            </div>
            <!-- PESTAÑAS DE NAVEGACIÓN -->
            <nav class="flex flex-wrap gap-2 bg-white/20 p-2 rounded-2xl backdrop-blur-md">
                <a href="/?tab=tienda" class="px-4 py-2 rounded-xl font-semibold transition {% if tab == 'tienda' %}bg-white text-purple-700 shadow{% else %}text-white hover:bg-white/10{% endif %}">✨ Tienda</a>
                <a href="/?tab=carrito" class="px-4 py-2 rounded-xl font-semibold transition relative {% if tab == 'carrito' %}bg-white text-purple-700 shadow{% else %}text-white hover:bg-white/10{% endif %}">🛒 Carrito</a>
                <a href="/?tab=pedidos" class="px-4 py-2 rounded-xl font-semibold transition {% if tab == 'pedidos' %}bg-white text-purple-700 shadow{% else %}text-white hover:bg-white/10{% endif %}">📦 Pedidos</a>
                <a href="/?tab=clientes" class="px-4 py-2 rounded-xl font-semibold transition {% if tab == 'clientes' %}bg-white text-purple-700 shadow{% else %}text-white hover:bg-white/10{% endif %}">👥 Clientes</a>
                <a href="/?tab=admin" class="px-4 py-2 rounded-xl font-semibold transition {% if tab == 'admin' %}bg-white text-purple-700 shadow{% else %}text-white hover:bg-white/10{% endif %}">⚙️ Inventario</a>
            </nav>
        </div>
    </header>

    <main class="container mx-auto px-6 py-8">

        <!-- ================= APARTADO 1: TIENDA / CATÁLOGO ================= -->
        {% if tab == 'tienda' %}
        <div class="mb-8">
            <h2 class="text-2xl font-bold text-gradient mb-2">Catálogo de Productos</h2>
            <p class="text-slate-500 mb-6">Elige tus productos favoritos y agrégalos al carrito.</p>

            <div class="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-4 gap-6">
                {% for p in productos %}
                <div class="bg-white rounded-2xl shadow-md overflow-hidden border border-purple-100 hover:shadow-xl transition flex flex-col justify-between">
                    <div class="p-5">
                        <span class="text-xs font-bold uppercase tracking-wider px-2.5 py-1 bg-pink-100 text-pink-700 rounded-full">{{ p.categoria }}</span>
                        <h3 class="font-bold text-lg mt-3 text-slate-700">{{ p.nombre }}</h3>
                        <p class="text-2xl font-extrabold text-purple-600 mt-2">${{ "%.2f"|format(p.precio) }}</p>
                        <p class="text-xs text-slate-400 mt-1">Stock disponible: <span class="font-semibold text-slate-600">{{ p.stock }}</span></p>
                    </div>
                    <div class="p-5 pt-0">
                        <form action="/add_cart" method="POST">
                            <input type="hidden" name="producto_id" value="{{ p.id }}">
                            <div class="flex items-center gap-2 mb-3">
                                <label class="text-xs font-medium text-slate-500">Cant:</label>
                                <input type="number" name="cantidad" value="1" min="1" max="{{ p.stock }}" class="w-16 p-1 border rounded-lg text-center text-sm focus:ring focus:ring-purple-300">
                            </div>
                            <button type="submit" class="w-full bg-gradient-to-r from-pink-500 to-purple-600 text-white font-semibold py-2.5 rounded-xl hover:opacity-90 shadow-md transition">
                                Agregar al Carrito 🛍️
                            </button>
                        </form>
                    </div>
                </div>
                {% endfor %}
            </div>
        </div>
        {% endif %}

        <!-- ================= APARTADO 2: CARRITO Y TICKET ================= -->
        {% if tab == 'carrito' %}
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <!-- Lista del Carrito -->
            <div class="lg:col-span-2 bg-white p-6 rounded-2xl shadow-md border border-purple-100">
                <h2 class="text-2xl font-bold text-gradient mb-4">Tu Carrito de Compras</h2>
                {% if carrito %}
                <div class="overflow-x-auto">
                    <table class="w-full text-left border-collapse">
                        <thead>
                            <tr class="bg-purple-50 text-purple-800 text-sm">
                                <th class="p-3 rounded-l-xl">Producto</th>
                                <th class="p-3">Precio</th>
                                <th class="p-3">Cantidad</th>
                                <th class="p-3">Subtotal</th>
                                <th class="p-3 rounded-r-xl">Acción</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% set ns = namespace(total=0) %}
                            {% for item in carrito %}
                            {% set sub = item.precio * item.cantidad %}
                            {% set ns.total = ns.total + sub %}
                            <tr class="border-b hover:bg-slate-50">
                                <td class="p-3 font-medium text-slate-700">{{ item.nombre }}</td>
                                <td class="p-3 text-slate-600">${{ "%.2f"|format(item.precio) }}</td>
                                <td class="p-3 text-slate-600">{{ item.cantidad }}</td>
                                <td class="p-3 font-bold text-purple-600">${{ "%.2f"|format(sub) }}</td>
                                <td class="p-3">
                                    <a href="/remove_cart/{{ loop.index0 }}" class="text-pink-500 hover:text-pink-700 font-semibold text-sm">Eliminar ❌</a>
                                </td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
                <div class="mt-6 flex justify-between items-center bg-purple-50 p-4 rounded-xl">
                    <span class="text-lg font-bold text-purple-900">Total a Pagar:</span>
                    <span class="text-2xl font-extrabold text-purple-700">${{ "%.2f"|format(ns.total) }}</span>
                </div>
                {% else %}
                <div class="text-center py-12">
                    <span class="text-5xl">🛒</span>
                    <p class="text-slate-400 mt-3">Tu carrito está vacío. ¡Explora la tienda y añade productos!</p>
                    <a href="/?tab=tienda" class="inline-block mt-4 px-6 py-2 bg-purple-600 text-white rounded-xl font-semibold shadow hover:bg-purple-700 transition">Ir a la Tienda</a>
                </div>
                {% endif %}
            </div>

            <!-- Checkout / Datos de Compra y Generar Ticket -->
            <div class="bg-white p-6 rounded-2xl shadow-md border border-purple-100 h-fit">
                <h2 class="text-xl font-bold text-slate-700 mb-4">Finalizar Pedido</h2>
                <form action="/checkout" method="POST" class="space-y-4">
                    <div>
                        <label class="block text-sm font-semibold text-slate-600 mb-1">Seleccionar Cliente:</label>
                        <select name="cliente_id" required class="w-full p-2.5 border rounded-xl bg-slate-50 focus:ring focus:ring-purple-300">
                            <option value="">-- Elige un cliente --</option>
                            {% for c in clientes %}
                            <option value="{{ c.id }}">{{ c.nombre }} ({{ c.telefono }})</option>
                            {% endfor %}
                        </select>
                    </div>
                    <button type="submit" {% if not carrito %}disabled{% endif %} class="w-full bg-gradient-to-r from-blue-600 to-purple-600 text-white font-bold py-3 rounded-xl shadow-lg hover:opacity-90 transition {% if not carrito %}opacity-50 cursor-not-allowed{% endif %}">
                        Generar Ticket y Enviar Pedido 🧾
                    </button>
                </form>

                {% if ultimo_ticket %}
                <div class="mt-6 p-4 bg-slate-900 text-green-400 font-mono text-xs rounded-xl shadow-inner border border-green-500/30">
                    <h3 class="text-center font-bold text-white mb-1 text-sm">🌸 PAPELERÍA EVA 🌸</h3>
                    <p class="text-center text-slate-400 text-[10px] mb-2">TICKET DE COMPRA</p>
                    <p>Folio: #{{ ultimo_ticket.folio }}</p>
                    <p>Fecha: {{ ultimo_ticket.fecha }}</p>
                    <p>Cliente: {{ ultimo_ticket.cliente }}</p>
                    <p class="border-t border-dashed border-slate-700 my-2 pt-2">Productos:</p>
                    {% for prod in ultimo_ticket['items'] %}
                    <p>{{ prod.cantidad }}x {{ prod.nombre }} - ${{ "%.2f"|format(prod.precio * prod.cantidad) }}</p>
                    {% endfor %}
                    <p class="border-t border-dashed border-slate-700 my-2 pt-2 text-sm font-bold text-white">TOTAL: ${{ "%.2f"|format(ultimo_ticket.total) }}</p>
                </div>
                {% endif %}

                {% if ultimo_mensaje %}
                <div class="mt-4 p-4 bg-emerald-50 border border-emerald-200 rounded-xl">
                    <h4 class="font-bold text-emerald-800 text-sm mb-1">💬 Notificación enviada al local:</h4>
                    <p class="text-emerald-700 text-xs whitespace-pre-line bg-white p-3 rounded-lg border border-emerald-100">{{ ultimo_mensaje }}</p>
                </div>
                {% endif %}
            </div>
        </div>
        {% endif %}

        <!-- ================= APARTADO 3: PEDIDOS ================= -->
        {% if tab == 'pedidos' %}
        <div class="bg-white p-6 rounded-2xl shadow-md border border-purple-100">
            <h2 class="text-2xl font-bold text-gradient mb-4">Historial de Pedidos Recibidos</h2>
            {% if pedidos %}
            <div class="overflow-x-auto">
                <table class="w-full text-left border-collapse">
                    <thead>
                        <tr class="bg-purple-50 text-purple-800 text-sm">
                            <th class="p-3 rounded-l-xl">Folio</th>
                            <th class="p-3">Fecha</th>
                            <th class="p-3">Cliente</th>
                            <th class="p-3">Detalle</th>
                            <th class="p-3">Total</th>
                            <th class="p-3 rounded-r-xl">Estado</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for ped in pedidos %}
                        <tr class="border-b hover:bg-slate-50">
                            <td class="p-3 font-bold text-purple-600">#{{ ped.folio }}</td>
                            <td class="p-3 text-slate-500 text-sm">{{ ped.fecha }}</td>
                            <td class="p-3 font-medium text-slate-700">{{ ped.cliente }}</td>
                            <td class="p-3 text-xs text-slate-600">
                                {% for it in ped['items'] %}
                                <span>{{ it.cantidad }}x {{ it.nombre }}</span><br>
                                {% endfor %}
                            </td>
                            <td class="p-3 font-bold text-slate-700">${{ "%.2f"|format(ped.total) }}</td>
                            <td class="p-3"><span class="px-2.5 py-1 bg-green-100 text-green-700 text-xs font-bold rounded-full">Completado ✅</span></td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
            {% else %}
            <div class="text-center py-12">
                <span class="text-5xl">📦</span>
                <p class="text-slate-400 mt-3">Aún no hay pedidos registrados.</p>
            </div>
            {% endif %}
        </div>
        {% endif %}

        <!-- ================= APARTADO 4: CLIENTES ================= -->
        {% if tab == 'clientes' %}
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
            <!-- Tabla de Clientes -->
            <div class="md:col-span-2 bg-white p-6 rounded-2xl shadow-md border border-purple-100">
                <h2 class="text-2xl font-bold text-gradient mb-4">Directorio de Clientes</h2>
                <div class="overflow-x-auto">
                    <table class="w-full text-left border-collapse">
                        <thead>
                            <tr class="bg-purple-50 text-purple-800 text-sm">
                                <th class="p-3 rounded-l-xl">Nombre</th>
                                <th class="p-3">Teléfono</th>
                                <th class="p-3 rounded-r-xl">Correo</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for c in clientes %}
                            <tr class="border-b hover:bg-slate-50">
                                <td class="p-3 font-medium text-slate-700">{{ c.nombre }}</td>
                                <td class="p-3 text-slate-600">{{ c.telefono }}</td>
                                <td class="p-3 text-slate-600">{{ c.correo }}</td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- Formulario Nuevo Cliente -->
            <div class="bg-white p-6 rounded-2xl shadow-md border border-purple-100 h-fit">
                <h2 class="text-xl font-bold text-slate-700 mb-4">Registrar Cliente</h2>
                <form action="/add_client" method="POST" class="space-y-4">
                    <div>
                        <label class="block text-sm font-semibold text-slate-600 mb-1">Nombre Completo:</label>
                        <input type="text" name="nombre" required class="w-full p-2.5 border rounded-xl bg-slate-50 focus:ring focus:ring-purple-300">
                    </div>
                    <div>
                        <label class="block text-sm font-semibold text-slate-600 mb-1">Teléfono:</label>
                        <input type="text" name="telefono" required class="w-full p-2.5 border rounded-xl bg-slate-50 focus:ring focus:ring-purple-300">
                    </div>
                    <div>
                        <label class="block text-sm font-semibold text-slate-600 mb-1">Correo Electrónico:</label>
                        <input type="email" name="correo" required class="w-full p-2.5 border rounded-xl bg-slate-50 focus:ring focus:ring-purple-300">
                    </div>
                    <button type="submit" class="w-full bg-gradient-to-r from-pink-500 to-purple-600 text-white font-bold py-2.5 rounded-xl shadow hover:opacity-90 transition">
                        Guardar Cliente 👤
                    </button>
                </form>
            </div>
        </div>
        {% endif %}

        <!-- ================= APARTADO 5: INVENTARIO / ADMIN ================= -->
        {% if tab == 'admin' %}
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
            <!-- Tabla de Inventario -->
            <div class="md:col-span-2 bg-white p-6 rounded-2xl shadow-md border border-purple-100">
                <h2 class="text-2xl font-bold text-gradient mb-4">Administrar Inventario</h2>
                <div class="overflow-x-auto">
                    <table class="w-full text-left border-collapse">
                        <thead>
                            <tr class="bg-purple-50 text-purple-800 text-sm">
                                <th class="p-3 rounded-l-xl">Producto</th>
                                <th class="p-3">Categoría</th>
                                <th class="p-3">Precio</th>
                                <th class="p-3 rounded-r-xl">Stock</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for p in productos %}
                            <tr class="border-b hover:bg-slate-50">
                                <td class="p-3 font-medium text-slate-700">{{ p.nombre }}</td>
                                <td class="p-3 text-slate-500 text-xs"><span class="px-2 py-1 bg-blue-50 text-blue-600 rounded-lg">{{ p.categoria }}</span></td>
                                <td class="p-3 text-slate-600">${{ "%.2f"|format(p.precio) }}</td>
                                <td class="p-3 font-bold text-purple-600">{{ p.stock }}</td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- Formulario Nuevo Producto -->
            <div class="bg-white p-6 rounded-2xl shadow-md border border-purple-100 h-fit">
                <h2 class="text-xl font-bold text-slate-700 mb-4">Nuevo Producto</h2>
                <form action="/add_product" method="POST" class="space-y-4">
                    <div>
                        <label class="block text-sm font-semibold text-slate-600 mb-1">Nombre:</label>
                        <input type="text" name="nombre" required class="w-full p-2.5 border rounded-xl bg-slate-50 focus:ring focus:ring-purple-300">
                    </div>
                    <div>
                        <label class="block text-sm font-semibold text-slate-600 mb-1">Categoría:</label>
                        <input type="text" name="categoria" required class="w-full p-2.5 border rounded-xl bg-slate-50 focus:ring focus:ring-purple-300">
                    </div>
                    <div>
                        <label class="block text-sm font-semibold text-slate-600 mb-1">Precio ($):</label>
                        <input type="number" step="0.01" name="precio" required class="w-full p-2.5 border rounded-xl bg-slate-50 focus:ring focus:ring-purple-300">
                    </div>
                    <div>
                        <label class="block text-sm font-semibold text-slate-600 mb-1">Stock:</label>
                        <input type="number" name="stock" required class="w-full p-2.5 border rounded-xl bg-slate-50 focus:ring focus:ring-purple-300">
                    </div>
                    <button type="submit" class="w-full bg-gradient-to-r from-purple-600 to-blue-600 text-white font-bold py-2.5 rounded-xl shadow hover:opacity-90 transition">
                        Guardar Producto 📚
                    </button>
                </form>
            </div>
        </div>
        {% endif %}

    </main>
</body>
</html>
"""


# --- RUTAS DE LA APLICACIÓN ---
@app.route("/")
def index():
    tab = request.args.get("tab", "tienda")
    global ultimo_ticket, ultimo_mensaje
    return render_template_string(
        HTML_TEMPLATE,
        tab=tab,
        productos=productos,
        clientes=clientes,
        pedidos=pedidos,
        carrito=carrito,
        ultimo_ticket=ultimo_ticket,
        ultimo_mensaje=ultimo_mensaje,
    )


@app.route("/add_cart", methods=["POST"])
def add_cart():
    try:
        prod_id = int(request.form.get("producto_id"))
        cantidad = int(request.form.get("cantidad"))
    except ValueError:
        return redirect(url_for("index", tab="tienda"))

    prod = next((p for p in productos if p["id"] == prod_id), None)
    if prod and cantidad > 0:
        existente = next(
            (item for item in carrito if item["id"] == prod_id), None
        )
        if existente:
            existente["cantidad"] += cantidad
        else:
            carrito.append(
                {
                    "id": prod["id"],
                    "nombre": prod["nombre"],
                    "precio": prod["precio"],
                    "cantidad": cantidad,
                }
            )
    return redirect(url_for("index", tab="carrito"))


@app.route("/remove_cart/<int:index>")
def remove_cart(index):
    if 0 <= index < len(carrito):
        carrito.pop(index)
    return redirect(url_for("index", tab="carrito"))


@app.route("/checkout", methods=["POST"])
def checkout():
    global carrito, ultimo_ticket, ultimo_mensaje
    if not carrito:
        return redirect(url_for("index", tab="carrito"))

    try:
        cliente_id = int(request.form.get("cliente_id"))
    except ValueError:
        return redirect(url_for("index", tab="carrito"))

    cliente = next((c for c in clientes if c["id"] == cliente_id), None)
    cliente_nombre = cliente["nombre"] if cliente else "Cliente General"
    cliente_tel = cliente["telefono"] if cliente else "S/N"

    total = sum(item["precio"] * item["cantidad"] for item in carrito)
    folio = len(pedidos) + 1001
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M")

    nuevo_pedido = {
        "folio": folio,
        "fecha": fecha_actual,
        "cliente": cliente_nombre,
        "items": list(carrito),
        "total": total,
    }
    pedidos.append(nuevo_pedido)

    ultimo_ticket = {
        "folio": folio,
        "fecha": fecha_actual,
        "cliente": cliente_nombre,
        "items": list(carrito),
        "total": total,
    }

    detalle_str = "\n".join(
        [f"- {i['cantidad']}x {i['nombre']}" for i in carrito]
    )
    ultimo_mensaje = f"🌸 [PAPELERÍA EVA] ¡NUEVO PEDIDO #{folio}! 🌸\nCliente: {cliente_nombre} ({cliente_tel})\nProductos:\n{detalle_str}\nTotal: ${total:.2f}\n¡Pedido listo para procesar!"

    carrito = []

    return redirect(url_for("index", tab="carrito"))


@app.route("/add_client", methods=["POST"])
def add_client():
    nombre = request.form.get("nombre")
    telefono = request.form.get("telefono")
    correo = request.form.get("correo")
    nuevo_id = len(clientes) + 1
    clientes.append(
        {"id": nuevo_id, "nombre": nombre, "telefono": telefono, "correo": correo}
    )
    return redirect(url_for("index", tab="clientes"))


@app.route("/add_product", methods=["POST"])
def add_product():
    nombre = request.form.get("nombre")
    categoria = request.form.get("categoria")
    try:
        precio = float(request.form.get("precio"))
        stock = int(request.form.get("stock"))
    except ValueError:
        return redirect(url_for("index", tab="admin"))

    nuevo_id = len(productos) + 1
    productos.append(
        {
            "id": nuevo_id,
            "nombre": nombre,
            "precio": precio,
            "stock": stock,
            "categoria": categoria,
        }
    )
    return redirect(url_for("index", tab="admin"))



if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )
