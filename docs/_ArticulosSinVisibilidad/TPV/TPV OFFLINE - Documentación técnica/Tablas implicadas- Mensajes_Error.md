# Tablas implicadas: Mensajes_Error

Tabla que recoge todos los errores generados en los diferentes procesos de Entrada, Internos y Salida. Esta tabla está preparada para ser procesada por el servicio y gestionar cada error con un envío de mensaje por el ERP o email automático como notificación (actualmente no está completamente desarrollada la funcionalidad).

  

![](../../../docs_assets/images/XJkvFwC_EWSVurYJr9kNhC5Ecwpg6ChK0g.png)

Los campos de la tabla son:

  * IdMensaje : identificador de la tabla y clave primaria.
  * IdEstado : estado del mensaje. Puesto que se puede procesar el propio mensaje de error respeta los estados de la tabla Mensajes_Estados.
  * TextoMensaje : el texto de error original del mensaje de entrada, interno o salida que dio el error.
  * TextoError : puesto que el mensaje de error también es gestionado por el servicio es susceptible de dar error (por ejemplo, no se puede enviar por correo). El campo TextoError recoge el error generado al procesar dicho mensaje.
  * FechaProcesado : fecha en la que el servicio a procesado el mensaje.
  * Reintentos : número de veces que el servicio ha procesado el mensaje antes de marcarlo como finalizado o erróneo.
  * Objeto : objeto que ha generado el mensaje (Mensajes_Internos, Mensajes_Entrada, Mensajes_Salida).
  * IdDocobjeto : idDoc del mensaje (Mensajes_internos, Mensajes_Entrada, Mensajes_Salida) que ha generado el mensaje de error.
  * Id_Email : no utilizado.