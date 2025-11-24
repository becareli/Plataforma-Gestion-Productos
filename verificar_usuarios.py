import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tienda_online.settings')
django.setup()

from django.contrib.auth.models import User

print("\n=== USUARIOS EN LA BASE DE DATOS ===\n")
usuarios = User.objects.all()

for u in usuarios:
    grupos = ', '.join([g.name for g in u.groups.all()]) or 'Sin grupo'
    print(f"Usuario: {u.username}")
    print(f"  - Email: {u.email}")
    print(f"  - Staff: {u.is_staff}")
    print(f"  - Superuser: {u.is_superuser}")
    print(f"  - Grupos: {grupos}")
    print()

print(f"Total de usuarios: {usuarios.count()}")