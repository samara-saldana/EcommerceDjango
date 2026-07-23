from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Producto, Usuario, Orden, DetalleOrden
from .serializers import ProductoSerializers, UsuarioSerializers, OrdenSerializers, DetalleOrdenSerializers


# Create your views here.
class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializers
    permission_classes = [IsAuthenticated]

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializers
    permission_classes = [IsAuthenticated]

class OrdenViewSet(viewsets.ModelViewSet):
    queryset = Orden.objects.all()
    serializer_class = OrdenSerializers
    permission_classes = [IsAuthenticated]

class DetalleOrdenViewSet(viewsets.ModelViewSet):
    queryset = DetalleOrden.objects.all()
    serializer_class = DetalleOrdenSerializers
    permission_classes = [IsAuthenticated]