from django.shortcuts import render
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied

@login_required
@permission_required('productos.view_producto', raise_exception=True)
def lista_productos(request):
    return render(request, 'productos/lista.html')
