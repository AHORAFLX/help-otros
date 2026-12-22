# Tablas implicadas: Mensajes_XSD_Def

Con la información contenida en esta tabla y en la tabla Mensajes_XSD_Def_Tablas, se construye de forma dinámica el XSD utilizado para validar el XML del mensaje.

La estructura definida en estas tablas se utiliza también para generar el XML del mensaje de alta, modificación o borrado. Es decir, los campos que se incluyen en esta definición son los campos que incluirá el XML que se enviará a las aplicaciones de destino.

![](../../../docs_assets/images/z72Cv5lqBb1tdIQwWXWEwy88XAgzyL2Hhw.png)

Los campos de la tabla son:

  * IdXSD : identificador del XSD contenido en la tabla Mensajes_XSD
  * Orden : Orden del campo dentro del XML para la tabla indicada.
  * IdTabla : identificador de la tabla en Mensajes_XSD_Def_Tablas. Cada mensaje puede tener una o varias tablas asociadas.
  * Campo : campo del XML equivalente al campo de la tabla.
  * Obligatorio. Especifica si el XML debe de contener de forma obligatoria un nodo con el nombre del campo.
  * FuncionValidacion : determinados campos requieren una validación adicional al tipo de campo y su obligatoriedad. Para este tipo de validaciones más complejas se permite añadir una función que incluya toda la lógica necesaria. Ej. funCOM_MEN_VAL_IdContacto para la validación de contactos.
  * ValorPorDefecto : se define un valor por defecto para el campo de forma que, si es obligatorio y el mensaje XML no contiene ese campo, el propio sistema lo añadirá al XML con este valor por defecto.
  * Estandar : actualmente no se permite personalizar los mensajes y, por tanto, todos los registros de la tabla son Estandar.
  * Grupo : valor interno utilizado para agrupar campos en cálculos de claves.
  * TieneRelacionExterna : define si el campo debe guardar la relación entre el valor local y el valor remoto en la tabla Mensajes_Relacion_Externa