# Tablas implicadas: Mensajes_Aplicaciones_Catalogos

Es la tabla donde se define la relación entre la aplicación y el catálogo de mensajes (Central o Tienda) asociado a la aplicación, así como el estado de activación del mismo. Es decir, es donde se establece qué aplicación trabaja como Central y qué aplicación como Tienda.

![](../../../docs_assets/images/CxFRuZbs3VUBOiHRoowKOqm3BCLMo4uHag.png)

Los campos de la tabla son:

  * IdAplicacion : aplicación de la tabla Mensajes_Aplicaciones.
  * IdCatalogo : catálogo de mensajes de la tabla Mensajes_Catalogos
  * Activo : establece si el catálogo está activo para la aplicación definida. Un catálogo desactivado provoca que no se creen ni se pasen mensajes de sincronización hacia y desde la aplicación definida por el campo IdAplicacion