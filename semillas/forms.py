from django import forms
from semillas.models import Semilla, Cliente, DetallePedido, existe_acceso, crear_acceso

class SemillaForm(forms.ModelForm):
    class Meta:
        model = Semilla
        fields = '__all__'

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre']
        if len(nombre.strip()) < 3:
            raise forms.ValidationError('El nombre debe tener al menos 3 caracteres.')
        return nombre

    def clean_cantidad(self):
        cantidad = self.cleaned_data['cantidad']
        if cantidad < 0:
            raise forms.ValidationError('El stock no puede ser negativo.')
        return cantidad

    def clean_precio(self):
        precio = self.cleaned_data['precio']
        if precio < 1:
            raise forms.ValidationError('El precio por gramo debe ser mayor que 0.')
        return precio

class ClienteForm(forms.ModelForm):
    # contrasena del acceso del cliente (solo hace falta si el usuario aun no existe)
    password = forms.CharField(widget=forms.PasswordInput, min_length=8, required=False, label='Contraseña')

    class Meta:
        model = Cliente
        fields = ['usuario', 'nombre', 'correo']

    def clean_usuario(self):
        usuario = self.cleaned_data['usuario']
        if Cliente.objects.filter(usuario=usuario).exclude(pk=self.instance.pk).first() is not None:
            raise forms.ValidationError('Ya existe un cliente con ese usuario.')
        return usuario

    def clean_correo(self):
        correo = self.cleaned_data['correo']
        if '@' not in correo:
            raise forms.ValidationError('Ingrese un correo valido.')
        return correo

    def clean(self):
        datos = super().clean()
        usuario = datos.get('usuario')
        if usuario and not existe_acceso(usuario) and not datos.get('password'):
            self.add_error('password', 'Ingrese una contraseña para crear el acceso del cliente.')
        return datos

    def save(self, commit=True):
        cliente = super().save(commit=commit)
        crear_acceso(self.cleaned_data['usuario'], self.cleaned_data.get('password'))
        return cliente

class CompraForm(forms.ModelForm):
    class Meta:
        model = DetallePedido
        fields = ['cantidad']

    def clean_cantidad(self):
        cantidad = self.cleaned_data['cantidad']
        if cantidad < 1:
            raise forms.ValidationError('La cantidad debe ser al menos 1 gramo.')
        return cantidad