from django.db import models
from django.core.validators import MinValueValidator #la importe para haer la validacion de que el precio sea mayor que cero
from decimal import Decimal #la uso para hacer uso de decimales y no de folat

from django.core.exceptions import ValidationError  #para validacion de cantidad

# Create your models here.


class Usuario(models.Model):
    email = email = models.EmailField(
        max_length=254,  # Longitud máxima recomendada por RFC
        unique=True,     # Evita correos duplicados
        blank=False,     # Obligatorio
        null=False       # No permite valores nulos en la base de datos
    )
     
    name = models.CharField(max_length=100)

    def __str__(self):                                                                                      #Esto me pone el como lo quiero ver
        return f"{self.name} ({self.email})"
    

class Producto(models.Model):
    sku = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=100)
    precio = models.DecimalField(
        max_digits=10,                                                                                        #numero maximo de digitos
        decimal_places=2,                                                                                         #espacios decimales
        validators=[MinValueValidator(Decimal('0.01'))]  # mayor que 0
    )
    stock = models.IntegerField(validators=[MinValueValidator(0)]) #mayor o igual a cero

    def __str__(self):                                                                                      #Esto me pone el como lo quiero ver
        return f"{self.name} ({self.sku})"


class Orden(models.Model):
    CLASS_CHOICES = [
            ('PENDIENTE', 'Pendiente'),
            ('COMPLETADA', 'Completada'),
            ('CANCELADA', 'Cancelada'),
        ]
    usuario_id = models.ForeignKey(Usuario, on_delete=models.CASCADE)           # related_name='ordenes', si quiero acceder desde usuario como usuario.ordenes 
    precio = models.DecimalField(
            max_digits=10,                                                                                     #numero maximo de digitos
            decimal_places=2,                                                                    #espacios decimales
        )
    estado = models.CharField(max_length=20, choices=CLASS_CHOICES)     # "Pendiente", "Completada", "Cancelada"
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):                                                                                      #Esto me pone el como lo quiero ver
        return f"{self.fecha_creacion} ({self.estado})"


class DetalleOrden(models.Model):
    orden_id = models.ForeignKey(Orden, on_delete=models.CASCADE)                           # related_name='detalles', si quiero acceder desde detalle_orden como orden.detalles
    producto_id = models.ForeignKey(Producto, on_delete=models.CASCADE)                                   # related_name='detalles', si quiero acceder desde producto como producto.detalles 
    cantidad = models.IntegerField(validators=[MinValueValidator(1)]) #mayor o igual a uno
    precio_unitario_historico = models.DecimalField(
            max_digits=10,                                                                              #numero maximo de digitos
            decimal_places=2,                                                        #espacios decimales
        )

    def __str__(self):                                                                                      #Esto me pone el como lo quiero ver
        return f"{self.orden_id} ({self.producto_id})"

    def clean(self):    #me sirve para valida la cantidad que se ingresa y no supere al stok del producto
        super().clean()

        if self.producto_id and self.cantidad > self.producto_id.stock:
            raise ValidationError({
                "cantidad": f"Solo hay {self.producto_id.stock} unidades disponibles."
            })



            """Pra validar, nececito hacer detalle = DetalleOrden(cantidad=10, stock=5)
detalle.full_clean()  # Ejecuta clean() y valida los campos
detalle.save() y no solo save, ya que saeno manda a llamar a clean"""