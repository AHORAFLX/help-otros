# Procedimientos almacenados

Todos los procedimientos almacenados que intervienen en los procesos de comunicación empiezan por el prefijo pCOM_

Los procedimientos que comienzan por pCOM_MEN_API_ son procedimientos obsoletos que se utilizaban en el proceso de comunicación cuando la conexión con la API se realizaba desde SQL. El producto evolucionó y el control de los mensajes se realiza desde AHORA Servicio.

  

Los procedimientos pCOM_MEN_Centinela son procedimientos ideados para gestionar de forma automática y desatendida los mensajes que dan determinados errores que no se pueden solucionar antes de generarse, pero sí se pueden solucionar después, siempre de la misma forma. Por ejemplo: errores de interbloqueo por trabajar con tablas transaccionadas por otros procesos. Este procedimiento almacenado tiene un personalizado para su uso en implantaciones por parte de clientes o distribuidores.

  

Los procedimientos pCOM_MEN_ENT_ son aquellos que, debido a su complejidad, gestionan los mensajes de entrada (ENT) de una forma diferente al proceso estándar (merge con datos directos a tabla).

  

Los procedimientos estándar de mensajes de entrada son:

  * pCOM_MEN_Entrada
  * pCOM_MEN_Entrada_PERS
  * pCOM_MEN_Entrada_STD
  * pCOM_MEN_Entrada_XML

Siendo el primero el que gestiona la llamada al estándar y personalizado, y el último el que contiene toda la lógica de gestión de mensajes XML.

Los procedimientos pCOM_MEN_Error son los encargados de gestionar las inserciones en la tabla Mensajes_Error.

Los procedimientos que comienzan por pCOM_MEN_INT_ son procedimientos que permiten añadir lógica adicional al proceso estándar de generación de un mensaje de salida a partir de un mensaje interno (INT).

Los procedimientos que comienzan por pCOM_MEN_SAL_ son aquellos que, debido a su complejidad, gestionan los mensajes de salida (SAL) de una forma diferente al proceso estándar (XML generado a partir de datos directos de tabla).

Los procedimientos estándar de mensajes de salida son:

  * pCOM_MEN_Salida
  * pCOM_MEN_Salida_PERS
  * pCOM_MEN_Salida_STD
  * pCOM_MEN_Salida_XML

Siendo el primero el que gestiona la llamada al estándar y personalizado, y el último el que contiene toda la lógica de gestión de mensajes XML.

El resto de procedimientos pCOM_Mensajes_ se utilizan desde el módulo de comunicación para gestionar la creación de aplicaciones, activación y desactivación de catálogos y el resto de funcionalidades incluidas en el mismo.