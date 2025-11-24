# Plataforma de Gestión de Productos - Django

## Credenciales de Prueba

### Superusuario
- Username: admin
- Password: [tu_password]

### Usuarios de Prueba
1. **Administrador**
   - Username: admin_tienda
   - Grupo: Administradores
   - Permisos: Crear, Editar, Eliminar, Ver

2. **Gestor de Productos**
   - Username: gestor_productos
   - Grupo: Gestores de Productos
   - Permisos: Crear, Editar, Ver

3. **Empleado**
   - Username: empleado_tienda
   - Permisos: Solo Ver

## Instalación

1. Crear entorno virtual: `python -m venv venv`
2. Activar entorno: `venv\Scripts\activate` (Windows)
3. Instalar dependencias: `pip install django`
4. Aplicar migraciones: `python manage.py migrate`
5. Iniciar servidor: `python manage.py runserver`

## Acceso
- Admin: http://127.0.0.1:8000/admin/

## Datos de Prueba Precargados

El proyecto incluye usuarios, grupos y productos de prueba. Ver detalles en `INSTRUCCIONES_PROFESOR.md`

### Acceso Rápido
- **Admin:** admin / admin123
- **Usuario Administrador:** usuario_admin / admin123
- **Gestor:** gestor / gestor123
- **Usuario Normal:** usuario_normal / normal123