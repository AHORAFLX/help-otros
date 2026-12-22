# Tablas implicadas: Mensajes_Aplicaciones_Comunicacion

En esta tabla se establece la dirección de comunicación entre las aplicaciones. Una configuración normal sería un registro por cada relación central-tienda, y un solo registro desde la tienda a central. La información aquí contenida es la que utiliza el servicio para saber a qué aplicación debe de mandar los mensajes (Central a todas las tiendas y una tienda sólo a central).

  

![](../../../docs_assets/images/FbOm8xKO745njGVb7W9nxa9D8cmEQAHQwQ.png)

Los campos de la tabla son:

  * IdAplicacion : aplicación origen de la tabla Mensajes_Aplicaciones.
  * IdAplicacionDestino : aplicación destino a la que tendrá acceso la aplicación origen.