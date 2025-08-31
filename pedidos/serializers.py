from rest_framework import serializers
from .models import Categoria, Producto, Pedido, DetallePedido

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = "__all__"

class ProductoSerializer(serializers.ModelSerializer):
    categoria = CategoriaSerializer(read_only=True)
    categoria_id = serializers.PrimaryKeyRelatedField(
        queryset=Categoria.objects.all(), source="categoria", write_only=True
    )

    class Meta:
        model = Producto
        fields = ["id", "nombre", "descripcion", "precio", "imagen_url", "activo", "categoria", "categoria_id"]

class DetallePedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = DetallePedido
        fields = ["producto", "cantidad", "precio_unitario", "subtotal"]

class PedidoSerializer(serializers.ModelSerializer):
    detalles = DetallePedidoSerializer(many=True)
    class Meta:
        model = Pedido
        fields = ["id", "cliente", "fecha", "estado", "metodo_pago", "direccion_entrega", "total", "detalles"]
        read_only_fields = ["fecha", "total"]

    def create(self, validated_data):
        detalles_data = validated_data.pop("detalles", [])
        pedido = Pedido.objects.create(**validated_data)
        total = 0
        for d in detalles_data:
            subtotal = d["precio_unitario"] * d["cantidad"]
            total += subtotal
            DetallePedido.objects.create(pedido=pedido, subtotal=subtotal, **d)
        pedido.total = total
        pedido.save()
        return pedido
