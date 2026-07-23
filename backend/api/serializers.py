from rest_framework import serializers
from .models import Producto, Usuario, Orden, DetalleOrden


class ProductoSerializers(serializers.ModelSerializer):

    class Meta:
        model = Producto
        fields = ['id','sku', 'name', 'precio', 'stock']

class UsuarioSerializers(serializers.ModelSerializer):

    class Meta:
        model = Usuario
        fields = ['id','email', 'name']

class OrdenSerializers(serializers.ModelSerializer):

    class Meta:
        model = Orden
        fields = ['id','usuario_id', 'precio', 'estado', 'fecha_creacion']

class DetalleOrdenSerializers(serializers.ModelSerializer):

    class Meta:
        model = DetalleOrden
        fields = ['id','orden_id', 'producto_id', 'cantidad', 'precio_unitario_historico']