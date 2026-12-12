from django.contrib import admin
from .models import Semilla, Cliente, Pedido, DetallePedido
from .forms import ClienteForm

# Register your models here.
class ClienteAdmin(admin.ModelAdmin):
    form = ClienteForm
    list_display = ['usuario', 'nombre', 'correo']

admin.site.register(Semilla)
admin.site.register(Cliente, ClienteAdmin)
admin.site.register(Pedido)
admin.site.register(DetallePedido)