# Tablas implicadas: Mensajes_Entrada

Tabla de mensajes de entrada a la aplicación (base de datos). La API recibe los mensajes enviados por otra aplicación y los introduce en esta tabla a la espera de que el servicio los procese.

  

![](../../../docs_assets/images/aiBMdhFOtE-ED4SeXtpthMbnHmjMJyuxWg.png)

Los campos de la tabla son:

  * IdMensaje : identificador del mensaje.
  * Linea : línea del mensaje, un mismo mensaje podría tener varias líneas para gestionar.
  * IdAplicacionOrigen : aplicación de la que viene el mensaje.
  * IdAplicacionDestino : aplicación a la que se envía el mensaje.
  * IdTipo : tipo de mensaje, identificador de la tabla Mensajes_Tipos.
  * IdEstado : estado en el que se encuentra el mensaje, relacionado con la tabla Mensajes_Estados.
  * CodigoExterno : código utilizado para vincular el mensaje de entrada con el mensaje de salida de la aplicación origen. Normalmente se utiliza el patrón “IdAplicacion-IdMensaje-IdLinea” (2-1-1).
  * Fecha : fecha en la que se ha creado el mensaje de entrada.
  * FechaProcesado : fecha en la que el servicio ha procesado el mensaje.
  * Reintentos : número de veces que el servicio ha procesado el mensaje antes de marcarlo como finalizado o erróneo.
  * MensajeXML : XML con los datos que se deben procesar en la base de datos. Tienen toda la información necesaria e imprescindible para crear, modificar o eliminar uno o varios registros de la tabla asociada al mensaje.
  * TextoError : en caso de error (IdEstado = 4), muestra el texto del error generado.