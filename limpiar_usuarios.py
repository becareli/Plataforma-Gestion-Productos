import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tienda_online.settings')
django.setup()

from django.contrib.auth.models import User

# Usuarios a mantener
usuarios_mantener = ['admin', 'usuario_admin', 'gestor', 'usuario_normal']

# Eliminar usuarios antiguos
usuarios_eliminar = User.objects.exclude(username__in=usuarios_mantener)

print(f"\n=== Usuarios a eliminar ({usuarios_eliminar.count()}) ===")
for u in usuarios_eliminar:
    print(f"  - {u.username}")

confirmacion = input("\n¿Deseas eliminar estos usuarios? (si/no): ")

if confirmacion.lower() == 'si':
    count = usuarios_eliminar.count()
    usuarios_eliminar.delete()
    print(f"\n✓ {count} usuarios eliminados exitosamente")
    
    print("\n=== Usuarios restantes ===")
    for u in User.objects.all():
        print(f"  - {u.username}")
else:
    print("\nOperación cancelada")