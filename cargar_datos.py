import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tienda_online.settings')
django.setup()

from django.contrib.auth.models import User, Group, Permission
from productos.models import Producto
from django.contrib.contenttypes.models import ContentType

def crear_grupos_y_permisos():
    """Crear grupos con permisos específicos"""
    
    # Obtener el tipo de contenido del modelo Producto
    content_type = ContentType.objects.get_for_model(Producto)
    
    # Obtener permisos
    permiso_agregar = Permission.objects.get(codename='add_producto', content_type=content_type)
    permiso_modificar = Permission.objects.get(codename='change_producto', content_type=content_type)
    permiso_eliminar = Permission.objects.get(codename='delete_producto', content_type=content_type)
    permiso_ver = Permission.objects.get(codename='view_producto', content_type=content_type)
    
    # Crear grupo "Administradores"
    grupo_admin, created = Group.objects.get_or_create(name='Administradores')
    if created:
        grupo_admin.permissions.add(permiso_agregar, permiso_modificar, permiso_eliminar, permiso_ver)
        print("✓ Grupo 'Administradores' creado con permisos completos")
    
    # Crear grupo "Gestores de Productos"
    grupo_gestores, created = Group.objects.get_or_create(name='Gestores de Productos')
    if created:
        grupo_gestores.permissions.add(permiso_agregar, permiso_modificar, permiso_ver)
        print("✓ Grupo 'Gestores de Productos' creado (sin permiso de eliminar)")
    
    return grupo_admin, grupo_gestores

def crear_usuarios(grupo_admin, grupo_gestores):
    """Crear usuarios de prueba"""
    
    # 1. Superusuario (si no existe)
    if not User.objects.filter(username='admin').exists():
        superuser = User.objects.create_superuser(
            username='admin',
            email='admin@ejemplo.com',
            password='admin123'
        )
        print("✓ Superusuario creado: admin / admin123")
    
    # 2. Usuario Administrador
    if not User.objects.filter(username='usuario_admin').exists():
        usuario_admin = User.objects.create_user(
            username='usuario_admin',
            email='usuario_admin@ejemplo.com',
            password='admin123',
            first_name='Juan',
            last_name='Administrador'
        )
        usuario_admin.groups.add(grupo_admin)
        usuario_admin.is_staff = True
        usuario_admin.save()
        print("✓ Usuario Administrador creado: usuario_admin / admin123")
    
    # 3. Usuario Gestor de Productos
    if not User.objects.filter(username='gestor').exists():
        gestor = User.objects.create_user(
            username='gestor',
            email='gestor@ejemplo.com',
            password='gestor123',
            first_name='María',
            last_name='Gestora'
        )
        gestor.groups.add(grupo_gestores)
        gestor.is_staff = True
        gestor.save()
        print("✓ Usuario Gestor creado: gestor / gestor123")
    
    # 4. Usuario Normal (solo lectura)
    if not User.objects.filter(username='usuario_normal').exists():
        usuario_normal = User.objects.create_user(
            username='usuario_normal',
            email='normal@ejemplo.com',
            password='normal123',
            first_name='Pedro',
            last_name='Usuario'
        )
        usuario_normal.is_staff = True
        
        # Darle solo permiso de ver
        content_type = ContentType.objects.get_for_model(Producto)
        permiso_ver = Permission.objects.get(codename='view_producto', content_type=content_type)
        usuario_normal.user_permissions.add(permiso_ver)
        usuario_normal.save()
        print("✓ Usuario Normal creado: usuario_normal / normal123 (solo lectura)")

def crear_productos():
    """Crear productos de prueba"""
    
    productos = [
        {
            'nombre': 'Laptop Dell XPS 13',
            'descripcion': 'Laptop ultraligera con procesador Intel i7',
            'precio': 1299.99,
            'stock': 15
        },
        {
            'nombre': 'Mouse Logitech MX Master',
            'descripcion': 'Mouse inalámbrico ergonómico para profesionales',
            'precio': 99.99,
            'stock': 50
        },
        {
            'nombre': 'Teclado Mecánico RGB',
            'descripcion': 'Teclado mecánico con iluminación RGB personalizable',
            'precio': 149.99,
            'stock': 30
        },
        {
            'nombre': 'Monitor LG 27"',
            'descripcion': 'Monitor 4K IPS de 27 pulgadas',
            'precio': 399.99,
            'stock': 20
        },
        {
            'nombre': 'Auriculares Sony WH-1000XM4',
            'descripcion': 'Auriculares con cancelación de ruido premium',
            'precio': 349.99,
            'stock': 25
        },
    ]
    
    for prod_data in productos:
        producto, created = Producto.objects.get_or_create(
            nombre=prod_data['nombre'],
            defaults=prod_data
        )
        if created:
            print(f"✓ Producto creado: {producto.nombre}")

def main():
    print("\n=== Iniciando carga de datos ===\n")
    
    print("1. Creando grupos y permisos...")
    grupo_admin, grupo_gestores = crear_grupos_y_permisos()
    
    print("\n2. Creando usuarios...")
    crear_usuarios(grupo_admin, grupo_gestores)
    
    print("\n3. Creando productos...")
    crear_productos()
    
    print("\n=== ¡Datos cargados exitosamente! ===\n")
    print("Usuarios creados:")
    print("  - admin / admin123 (Superusuario)")
    print("  - usuario_admin / admin123 (Administrador - puede hacer todo)")
    print("  - gestor / gestor123 (Gestor - puede agregar y modificar)")
    print("  - usuario_normal / normal123 (Usuario común - solo lectura)")
    print("\nGrupos creados:")
    print("  - Administradores")
    print("  - Gestores de Productos")
    print("\nProductos: 5 productos de prueba cargados")

if __name__ == '__main__':
    main()