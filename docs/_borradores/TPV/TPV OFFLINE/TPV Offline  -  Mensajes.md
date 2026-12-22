# TPV Offline  -  Mensajes

Existen tres tipos diferentes de mensajes: 

  * Entrada
  * Internos
  * Salida

Cada uno de estos tipos se contextualizan respecto al nodo sobre el que se está visualizando, es decir, los mensajes de entrada del nodo Central son aquellos mensajes que recibe de alguna tienda, mientras que los de salida son los que el nodo Central envía a una tienda.

  

Los tres tipos de mensajes son gestionados y procesados por AHORA Servicio con una periodicidad estándar de 1 segundo. Cada segundo revisa, procesa y sincroniza los mensajes pendientes.

  

Los mensajes internos son mensajes generados como paso previo al mensaje de salida. Con el fin de evitar cargar de más tiempo de proceso a operaciones estándar que ya de por sí pueden resultar complejas y temporalmente costosas, se ha optado por generar un mensaje rápido a partir del cual el servicio genere un mensaje de salida. Se desacopla, de esta forma, la función estándar de creación, modificación y borrado de registros de la propia generación del mensaje a enviar a las tiendas, evitando ralentizar el sistema.

  

Ejemplo: una modificación de un proveedor generará un mensaje interno con el iddoc del proveedor, siendo el servicio el que, a partir de este iddoc, recuperará toda la información relevante y necesaria para enviar el mensaje de salida a cada una de las tiendas.

Los mensajes pasan por una serie de estados, dependientes del tipo de mensaje.

  * Pendientes: mensajes que todavía no se han procesado.
    * Los mensajes de entrada pendientes son aquellos que todavía no se ha procesado en la base de datos donde se reciben, es decir, todavía no se ha gestionado el alta, modificación, borrado o acción específica del registro o registros incluidos en el mensaje.
    * Los mensajes internos pendientes son aquellos que todavía no han originado un mensaje de salida asociado al mismo.
    * Los mensajes de salida pendientes son aquellos que todavía no se han mandado a la API destino (tienda).

  

  * Enviados: sólo es aplicable a los mensajes de salida. Un mensaje de salida se procesa dos veces, una primera vez para enviarlo a la API y una segunda vez para consultar el estado del mensaje en el destino. Puesto que la comunicación entre el servicio y la API es asíncrona (recibe confirmación de la recepción del mensaje, pero no confirmación sobre el estado del mensaje tras ser procesado), es necesaria una consulta periódica hasta que el nodo destino responde si el mensaje se ha procesado correctamente o ha generado algún error.

  

  * Bloqueados: mensajes que el servicio está procesando.

  

  * Erróneos: mensajes con error.
    * Los errores en mensajes de entrada son los errores propios de procesar el mensaje en la base de datos del nodo. Normalmente son errores funcionales asociados a operativa específica de los datos (errores controlados de procesos, triggers, etc).
    * Los errores de mensajes internos son errores derivados del intento de creación de un mensaje de salida. Es difícil que se den este tipo de errores puesto que la generación de mensajes de salida suele ser un proceso de obtención de datos, sin apenas elaboración funcional.
    * Los errores en mensajes de salida son una copia directa del error generado en el mensaje de entrada del nodo al que se envió el mensaje.

  

  * Finalizados: mensajes procesados en estado correcto.