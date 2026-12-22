# Tablas implicadas: Mensajes_Salida

Similar a Mensajes_Entrada y Mensajes_Interno. Es la tabla que, a partir de los mensajes internos, contiene los mensajes que el servicio enviará a la API o API’s de las aplicaciones destino definidas en la configuración del módulo de comunicación.

  

![](../../../docs_assets/images/BwC3GEEpA1Ywxscl5WVVrJykismItjqQGA.png)

Los campos de la tabla son:

  * IdMensaje : identificador del mensaje.
  * Linea : línea del mensaje, un mismo mensaje podría tener varias líneas para gestionar.
  * IdAplicacionOrigen : aplicación que origina el mensaje, normalmente la propia de la base de datos.
  * IdAplicacionDestino : aplicación a la que se envía el mensaje.
  * IdTipo : tipo de mensaje, identificador de la tabla Mensajes_Tipos
  * IdEstado : estado en el que se encuentra el mensaje, relacionado con la tabla Mensajes_Estados
  * Fecha : fecha en la que se ha creado el mensaje de entrada.
  * FechaProcesado : fecha en la que el servicio a procesado el mensaje.
  * IdDocmensajeInterno : idDoc de la tabla Mensajes_Internos a partir del cual se ha generado el mensaje de salida.
  * Reintentos : número de veces que el servicio ha procesado el mensaje antes de marcarlo como finalizado o erróneo.
  * MensajeXML : XML con los datos que se van a enviar a la aplicación destino.
  * TextoError : en caso de error (IdEstado = 4), muestra el texto del error generado.