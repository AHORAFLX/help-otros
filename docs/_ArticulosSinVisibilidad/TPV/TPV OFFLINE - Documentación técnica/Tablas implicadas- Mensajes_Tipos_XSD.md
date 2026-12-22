# Tablas implicadas: Mensajes_Tipos_XSD

Todos los mensajes generados por el sistema de comunicación trabajan con datos en formato XML. Con el fin de validar tanto la estructura de estos datos como los tipos se generan, de forma dinámica, una serie de ficheros XSD con la estructura concreta definida para cada mensaje.

En esta tabla se guarda la relación del XSD con el mensaje. Cada mensaje podría tener uno más ficheros XSD de validación dependiendo de la aplicación sobre la que trabaja el mensaje.

![](../../../docs_assets/images/QSlL2lN6-oQKAxiz1e9zjfT3ops_D_No0Q.png)

Los campos de la tabla son:

  * IdTipo : Identificador que hace referencia al mensaje de la tabla Mensajes_Tipos
  * IdXSD : identificador que hace referencia al XSD de la tabla Mensajes_XSD
  * Idaplicacion : identificador que hace referencia a la aplicación de la tabla Mensajes_Aplicaciones.