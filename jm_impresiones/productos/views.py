from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Categoria, Producto, Pedido, DetallePedido

def home(request):
    productos_promocion = Producto.objects.all()[:4] # Obtiene los primeros 4 productos
    context = {
        'productos_promocion': productos_promocion
    }
    return render(request, 'productos/home.html', context)

def lista_productos(request):
    categorias = Categoria.objects.all()
    productos = Producto.objects.all()
    return render(request, 'productos/lista_productos.html', {
        'categorias': categorias,
        'productos': productos
    })

def productos_por_categoria(request, categoria_id):
    categorias = Categoria.objects.all()
    categoria_actual = get_object_or_404(Categoria, pk=categoria_id)
    productos = Producto.objects.filter(categoria=categoria_actual)
    return render(request, 'productos/lista_productos.html', {
        'categorias': categorias,
        'productos': productos,
        'categoria_actual': categoria_actual
    })

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, pk=producto_id)
    return render(request, 'productos/detalle_producto.html', {'producto': producto})

def agregar_al_carrito(request, producto_id):
    producto = get_object_or_404(Producto, pk=producto_id)
    carrito = request.session.get('carrito', {})
    
    if str(producto_id) in carrito:
        carrito[str(producto_id)]['cantidad'] += 1
    else:
        carrito[str(producto_id)] = {
            'nombre': producto.nombre,
            'precio': str(producto.precio),
            'cantidad': 1
        }
    
    request.session['carrito'] = carrito
    return redirect('lista_productos')

def ver_carrito(request):
    carrito = request.session.get('carrito', {})
    items_carrito = [
        (item_id, item_data['nombre'], item_data['cantidad'], float(item_data['precio']) * item_data['cantidad'])
        for item_id, item_data in carrito.items()
    ]
    total = sum(item[3] for item in items_carrito)

    return render(request, 'productos/carrito.html', {
        'items_carrito': items_carrito,
        'total': total
    })

def eliminar_del_carrito(request, producto_id):
    carrito = request.session.get('carrito', {})
    if str(producto_id) in carrito:
        del carrito[str(producto_id)]
        request.session['carrito'] = carrito
    return redirect('ver_carrito')

def finalizar_compra(request):
    if not request.user.is_authenticated:
        return redirect('login') # Redirige al login si el usuario no está autenticado

    carrito = request.session.get('carrito', {})
    if not carrito:
        return redirect('lista_productos')

    # El resto de tu lógica para crear el pedido, que ahora sí se ejecutará con un usuario válido
    total_pedido = sum(float(item['precio']) * item['cantidad'] for item in carrito.values())
    pedido = Pedido.objects.create(usuario=request.user, total=total_pedido, estado='pendiente')

    for producto_id, item_data in carrito.items():
        producto = get_object_or_404(Producto, pk=producto_id)
        DetallePedido.objects.create(
            pedido=pedido,
            producto=producto,
            cantidad=item_data['cantidad'],
        )

    del request.session['carrito']
    return render(request, 'productos/compra_exitosa.html', {'pedido': pedido})

def registro_usuario(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login') # Redirige al login después de un registro exitoso
    else:
        form = UserCreationForm()
    return render(request, 'registration/registro.html', {'form': form})

def contacto(request):
    return render(request, 'productos/contacto.html')


