from django.db import models
from django.conf import settings

# Create your models here.
class Categoria(models.Model):
    codigo = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=20)

    #class Meta:
    #    managed = False
    #    db_table = 'categoria'

    def __str__(self):
        return self.nombre        

class Pedido(models.Model):
    fecha = models.DateField()
    cliente = models.ForeignKey(settings.AUTH_USER_MODEL, models.DO_NOTHING)

    #class Meta:
    #    managed = False
    #    db_table = 'pedido'      

class PedidoDetalle(models.Model):
    pedido = models.ForeignKey(Pedido, models.DO_NOTHING, primary_key=True)
    producto= models.ForeignKey('Producto', models.DO_NOTHING, db_column='prd_codigo')
    precio = models.IntegerField()
    cantidad = models.IntegerField()

    #class Meta:
    #    managed = False
    #    db_table = 'pedido_detalle'          

class Producto(models.Model):
    codigo = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)
    descripcion = models.CharField(max_length=100, blank=True, null=True)
    activo = models.BooleanField(blank=True, null=True)
    categoria = models.ForeignKey(Categoria, models.DO_NOTHING, db_column='cat_codigo')
    precio = models.IntegerField(default=0)
    file = models.FileField(upload_to='')

    #class Meta:
     #   managed = False
      #  db_table = 'producto'

    def __str__(self):
        return self.nombre          

class Stock(models.Model):
    producto = models.OneToOneField(Producto, models.DO_NOTHING, primary_key=True, db_column='prd_codigo')
    cantidad = models.IntegerField()

    #class Meta:
     #   managed = False
      #  db_table = 'stock'        