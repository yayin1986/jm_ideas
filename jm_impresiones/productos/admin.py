from django.contrib import admin
from .models import Categoria, Producto, Diseno, Pedido, DetallePedido

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'categoria')
    list_filter = ('categoria',)
    search_fields = ('nombre', 'descripcion')

@admin.register(Diseno)
class DisenoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'producto')
    list_filter = ('producto',)
    search_fields = ('nombre',)

# Inlines para ver los detalles del pedido en la página del pedido
class DetallePedidoInline(admin.TabularInline):
    model = DetallePedido
    extra = 0

# Registra el modelo de Pedido
@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'fecha_pedido', 'total', 'estado')
    list_filter = ('estado', 'fecha_pedido')
    inlines = [DetallePedidoInline]
    search_fields = ('usuario__username',)
    readonly_fields = ('usuario', 'total')