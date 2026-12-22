# Tablas implicadas: Mensajes_Catalogos_Comunicacion

En esta tabla se define la relación de los mensajes con el catálogo. Cada catálogo (TPV Central o TPV Tienda) tienen asociada una serie de mensajes por defecto, así como la tipología del propio mensaje (mensaje de entrada, de salida o de entrada y salida).

  

Por ejemplo:

El mensaje de creación y modificación de Artículo es un mensaje de salida para el catálogo TPV Central, es decir, cada vez que se crea o modifica un Artículo en el ERP se mandará un mensaje a las TPV’s.

El mismo mensaje es un mensaje de entrada para el catálogo de TPV Tienda, es decir, se procesarán los cambios recibidos desde Central, pero no se mandarán los cambios de Tienda a central.

La definición de todos los mensajes se recoge en esta tabla y, al activar el catálogo se activan y configuran para su correcto funcionamiento en un entorno offline.

![](../../../docs_assets/images/boHpddqOsY5sxIH8QRzjJelg1WW881fk0Q.png)

Los campos de la tabla son:

  

  * IdCatalogoComunicación : identificador de la tabla y clave primaria.
  * IdCatalogo : identificador del catálogo.
  * IdTipo : identificador del mensaje asociado al catálogo, es el id de la tabla. Mensajes_Tipos
  * IdClasificacion : identificador asociado al tipo de mensaje (Entrada, Salida, Entrada y Salida), relacionado con la tabla Mensajes_Tipos_Clasificacion.