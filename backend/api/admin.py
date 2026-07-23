from django.contrib import admin
from .models import Producto, Usuario, Orden, DetalleOrden


# Register your models here.
admin.site.register(Producto)
admin.site.register(Usuario)
admin.site.register(Orden)
admin.site.register(DetalleOrden)