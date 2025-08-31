from django.contrib import admin
from .models import Categoria, Producto, Pedido, DetallePedido

class DetallePedidoInline(admin.TabularInline):
    model = DetallePedido
    extra = 0

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ("id", "cliente", "fecha", "estado", "total")
    list_filter = ("estado", "fecha")
    inlines = [DetallePedidoInline]

admin.site.register(Categoria)
admin.site.register(Producto)
# Register your models here.
