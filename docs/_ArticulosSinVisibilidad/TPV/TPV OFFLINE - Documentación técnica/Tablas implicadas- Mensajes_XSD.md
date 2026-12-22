# Tablas implicadas: Mensajes_XSD

Formato definitivo del XSD generado a partir de la estructura del mensaje. Ningún mensaje, por defecto, tiene un XSD asignado puesto que la propia estructura del mensaje podría ser susceptible de variar en el cliente (personalizaciones). En su lugar se genere, de forma dinámica, el XSD del mensaje en el momento de su ejecución.

![](../../../docs_assets/images/8gLaNe7PkI1bYIZscfMEz-v9iQ4wo8Ztmg.png)

Los campos de la tabla son:

  * IdXSD : identificador de la tabla y clave primaria.
  * Descripción : texto descriptivo del XSD
  * EsquemaXSD : por defecto a NO. En el momento en el que se genera un XSD se almacena en este campo y se utiliza para validar los XML de los mensajes asociados.
  * NombreEsquemaXSD : nombre interno del esquema, habitualmente coincide con el nombre de la tabla principal del mensaje asociado.
  * IdTipo : identificador del mensaje asociado, valor de la tabla Mensajes_Tipos.