# Tablas implicadas: Mensajes_ XSD_Def_Tablas

Define el comportamiento del XSD y el XML generado en los mensajes respecto a la tabla o tablas gestionadas por el mensaje.

![](../../../docs_assets/images/Dmjx5WjnYYP-LkFFQfstjQ5iCAFBk5fYCQ.png)

Los campos de la tabla son:

  * IdXSD : identificador del XSD contenido en la tabla Mensajes_XSD
  * IdTabla : identificador de la Tabla
  * Tabla : nombre de la tabla que gestiona el mensaje o procedimiento almacenado que se ejecutará de forma directa sin pasar por el sistema de comunicación.
  * GeneraRelacionExterna : define si el campo debe guardar la relación entre el valor local y el valor remoto de la clave primaria de la tabla en Mensajes_Relacion_Externa.
  * DefExcluyentes : un valor de 1 supone generar un XSD (o XML del mensaje) con todos los campos de la tabla excepto los campos incluidos en Mensajes_XSD_Def para esta tabla. Muchos de los mensajes requieren pasar toda la información de la tabla excepto los últimos tres campos (IdDoc, Usuario, FechaInsertUpdate). Para no tener que introducir todos los campos en la tabla Mensajes_XSD_Def, y no tener que mantenerla cuando se añadan nuevos campos, se define la tabla como DefExcluyentes y se incluyen estos tres campos en Mensajes_XSD_Def.
  * CondicionINNER : Cuando un mensaje gestiona más de una tabla y las tablas secundarias no tienen la propia clave primaria del mensaje, es necesario definir la condición de unión entre las tablas. Ej: El mensaje de Cajas_Cierres contiene información de la tabla Cajas_Cierres y Cajas_Cierres_Monedas. Es necesaria una condición para vincular ambas tablas (Cajas_Cierres X INNER JOIN Cajas_Cierres_Monedas T ON X.IdCierre = T.IdCierre)
  * UtilizarID : si está habilitado el dato generado a partir del XML del mensaje reutilizará el identificador o clave primaria de la tabla del origen como identificador de registro generado en la base de datos local. Utilizado, por ejemplo, para emplear el mismo IdArticulo en todas las bases de datos.
  * DehabilitarTriggers : Algunos mensajes requieren que se deshabiliten los triggers de la tabla para poder gestionar las operaciones de creación, modificación o borrado. Esto, no obstante, es una condición extrema que sólo se utiliza cuando no hay opción alternativa y se está completamente seguro de que no generará ningún tipo de inconsistencia en los datos.