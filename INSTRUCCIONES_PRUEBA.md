# Instrucciones para Probar el Sistema

## Usuarios Creados

1. **Superusuario**
   - Usuario: `admin`
   - Contraseña: `admin123`
   - Permisos: Acceso completo a todo

2. **Usuario Administrador**
   - Usuario: `usuario_admin`
   - Contraseña: `admin123`
   - Grupo: Administradores
   - Permisos: Puede agregar, modificar, eliminar y ver productos

3. **Usuario Gestor**
   - Usuario: `gestor`
   - Contraseña: `gestor123`
   - Grupo: Gestores de Productos
   - Permisos: Puede agregar, modificar y ver productos (NO puede eliminar)

4. **Usuario Normal**
   - Usuario: `usuario_normal`
   - Contraseña: `normal123`
   - Grupo: Ninguno
   - Permisos: Solo puede ver productos (lectura)

## Grupos Creados

- **Administradores**: Permisos completos sobre productos
- **Gestores de Productos**: Pueden agregar y modificar, pero no eliminar

## Productos Cargados

Se han creado 5 productos de prueba en el sistema.

## Cómo Probar

1. Iniciar el servidor: `python manage.py runserver`
2. Acceder a: http://127.0.0.1:8000/admin/
3. Probar con cada usuario para verificar los permisos