import unicodedata
from django.contrib.auth.models import User
from django.shortcuts import render, get_object_or_404
from .models import Producto, Pedido


def inicio(request):
    productos = Producto.objects.all()
    return render(request, 'tienda/inicio.html', {'productos': productos})


def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    return render(request, 'tienda/detalle.html', {'producto': producto})


def productos_por_categoria(request, nombre_categoria):
    # Convierte "Iluminación" -> "iluminacion" (sin acentos y en minúsculas)
    categoria_limpia = ''.join(
        c for c in unicodedata.normalize('NFD', nombre_categoria)
        if unicodedata.category(c) != 'Mn'
    ).lower()

    productos = Producto.objects.filter(categoria__icontains=categoria_limpia)
    return render(request, 'tienda/categoria.html', {
        'productos': productos,
        'titulo_categoria': nombre_categoria.capitalize()
    })


def nuestra_esencia(request):
    return render(request, 'tienda/nuestra_esencia.html')


def ver_bolsa(request):
    productos = Producto.objects.all()
    pedido_creado = None
    error_mensaje = None

    if request.method == 'POST':
        producto_id = request.POST.get('producto_id')
        cantidad_raw = request.POST.get('cantidad', '1')

        try:
            cantidad = max(1, int(cantidad_raw))
        except ValueError:
            cantidad = 1

        producto = get_object_or_404(Producto, id=producto_id)
        usuario = request.user if request.user.is_authenticated else User.objects.first()

        if usuario is None:
            error_mensaje = "No hay ningún usuario registrado en el sistema para asociar el pedido."
        else:
            pedido_creado = Pedido.objects.create(
                usuario=usuario,
                producto=producto,
                cantidad=cantidad,
                completado=False,
            )

    return render(request, 'tienda/bolsa.html', {
        'productos': productos,
        'pedido_creado': pedido_creado,
        'cliente_nombre': request.POST.get('cliente', '') if request.method == 'POST' else '',
        'direccion': request.POST.get('direccion', '') if request.method == 'POST' else '',
        'error_mensaje': error_mensaje,
    })