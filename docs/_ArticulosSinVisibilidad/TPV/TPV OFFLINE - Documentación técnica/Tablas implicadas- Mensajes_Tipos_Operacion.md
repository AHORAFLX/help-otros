# Tablas implicadas: Mensajes_Tipos_Operacion

Tabla dónde se definen los tipos de operaciones que gestionan los mensajes. Un mensaje puede comportarse como:

  * Notificación, sin modificaciones en registros de la base de datos
  * Alta o modificación, traducido en un merge de inserción y/o actualización de los datos del XML. En un mismo mensaje se puede crear nuevos registros y modificar existentes.
  * Baja, para eliminar registros.
  * Alta, para crear registros. Nos aseguramos que la acción sea siempre de inserción y no de modificación.
  * Modificación, para modificar registros.

![](../../../docs_assets/images/NoY56MY8fhJ_j4K8Qzgj1kVADToUxjrKow.png)

Los campos de la tabla son:

  * IdOperacion : Identificador de la tabla y clave primaria.
  * Descripción : texto descriptivo de la operación.