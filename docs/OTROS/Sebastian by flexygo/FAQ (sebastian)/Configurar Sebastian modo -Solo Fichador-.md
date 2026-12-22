# Configurar Sebastian modo "Solo Fichador"

La funcionalidad "Solo Fichador" de Sebastian permite utilizar exclusivamente el módulo de fichajes, de manera independiente del resto de las capacidades del sistema. Este enfoque simplificado está diseñado para organizaciones que solo necesitan registrar las entradas y salidas de sus empleados sin integrar otras funcionalidades más complejas.

###   

### Licencia "Solo Fichador"

Esta funcionalidad requiere una licencia específica denominada "Solo Fichador" , que habilita un entorno reducido y optimizado para el control de fichajes. La licencia incluye los siguientes usuarios:

  1. Admin : Usuario con rol de administración y perfil "Markings Manager" para gestionar los fichajes y usuarios.
  2. Usuario del Punto de Acceso : Asignado al dispositivo físico en el que se realizan los fichajes. Este usuario tiene el rol y perfil "Access Point".

> Nota: El usuario _Guest_ es un elemento predeterminado del sistema y no debe ser eliminado ni modificado para garantizar el correcto funcionamiento de la solución.

 *

### Configuración de Usuarios

  1. Usuario Admin :

     * Rol: _Admin_.
     * Perfil: _Markings Manager_.
     * Permisos: Gestión de usuarios, fichajes, y acceso al modo de desarrollo de la aplicación para actualizaciones.
  2. Usuario del Punto de Acceso :

     * Rol: _Access Point_.
     * Perfil: _Access Point_.
     * Asignado específicamente al dispositivo desde el que los empleados fichan.

 *

### Configuración del Punto de Acceso

La creación y configuración del punto de acceso se realiza siguiendo estos pasos:

  1. Acceder al menú superior: Mantenimiento > Fichajes y Localizaciones > Puntos de Acceso (con el perfil Markings Manager) oRRHH > Fichajes y Localizaciones > Puntos de Acceso (con el perfil Default profile).
  2. Crear un nuevo punto de acceso y asignarle el usuario configurado como _Access Point_.
  3. Iniciar sesión en el dispositivo (tablet, ordenador o móvil) desde el que se realizarán los fichajes utilizando las credenciales del usuario _Access Point_.

  

 *

### Funciones del Usuario Gestor de Marcajes

El usuario Admin, con el perfil _Markings Manager_ , tiene las siguientes responsabilidades y permisos:

  * Gestión de usuarios :
    * Crear y administrar usuarios empleados, definiendo los datos necesarios para su alta en el sistema.
  * Gestión de fichajes :
    * Visualizar y modificar los registros de fichajes según sea necesario.
  * Modo desarrollo :
    * Acceder al modo de desarrollo para tareas como la actualización de la versión de la aplicación o ajustes técnicos relacionados con el módulo.