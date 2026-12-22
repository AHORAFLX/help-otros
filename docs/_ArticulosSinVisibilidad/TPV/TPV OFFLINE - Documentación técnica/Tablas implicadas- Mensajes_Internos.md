# Tablas implicadas: Mensajes_Internos

Esta tabla es similar a las tablas Mensajes_Entrada y Mensajes_Salida. La introducción de los datos en esta tabla se lleva a cabo (mayoritariamente) desde los triggers creados dinámicamente tras la activación del catálogo. Se introduce un registro con todos los iddocs relacionados con el alta o modificación de los objetos, o con la clave primaria en caso de borrados. El servicio se encarga de procesar estos mensajes para generar el mensaje de salida final, mensaje que sí se enviará a todas las aplicaciones (API’s) susceptibles de recibirlos.

  

![](../../../docs_assets/images/CP8dWhP2Q9-NVPO1lsNHPjGE7-w75PhjLw.png)

  

Los campos de la tabla son:

  * IdMensaje : identificador del mensaje.
  * Linea : línea del mensaje, un mismo mensaje podría tener varias líneas para gestionar.
  * IdAplicacionDestino : aplicación a la que se envía el mensaje.
  * IdTipo : tipo de mensaje, identificador de la tabla Mensajes_Tipos.
  * IdEstado : estado en el que se encuentra el mensaje, relacionado con la tabla Mensajes_Estados.
  * Fecha : fecha en la que se ha creado el mensaje de entrada.
  * FechaProcesado : fecha en la que el servicio a procesado el mensaje.
  * Reintentos : número de veces que el servicio ha procesado el mensaje antes de marcarlo como finalizado o erróneo.
  * MensajeXML : XML con los iddocs a procesar en mensajes de salida.
  * TextoError : en caso de error (IdEstado = 4), muestra el texto del error generado.