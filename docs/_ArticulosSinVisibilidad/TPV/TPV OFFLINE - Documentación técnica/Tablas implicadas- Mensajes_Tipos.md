# Tablas implicadas: Mensajes_Tipos

Es la tabla con toda la información relevante sobre los mensajes que gestiona el módulo de comunicación. Cualquier objeto o tabla que no tenga una relación directa con un registro de esta tabla no será gestionado en los procesos de envío de información entre aplicaciones.

![](../../../docs_assets/images/PpyhFYSR8vzECCS2_eoN4t7ARupzAMjmHw.png)

Los campos de la tabla son:

  * IdTipo : identificador de la tabla y clave primaria.
  * Tipo : texto descriptivo del mensaje.
  * IdClasificacion : clasificación del mensaje como Entrada, Salida o Entrada y Salida. Relación con la tabla Mensajes_Tipos_Clasificacion. Este valor puede variar al activar el catálogo puesto que un mismo tipo es de entrada o salida dependiendo de si el catálogo es de central o de tienda.
  * IdOperacion : define qué acción se realiza con los datos del mensaje como notificar, crear o modificar, borrar, solo crear o solo modificar. Tiene relación con la tabla Mensajes_Tipos_Operacion.
  * Orden : define el orden del mensaje. En un entorno síncrono y relacional es necesario establecer qué mensajes deben de pasarse antes que otros. Con este orden se garantiza, por ejemplo, pasar los datos de tipos antes que los datos que se relacionan con esos tipos, evitando errores por foreing keys.
  * Observaciones : descripción más detallada del propio mensaje.
  * ProcesoEntrada : un mensaje puede gestionarse con un proceso estándar (pCOM_MEN_Entrada) que obtiene los datos XML y los gestiona aplicando merges sobre las tablas asociadas, o puede gestionarse con un proceso específico en el que incluir una lógica más compleja para gestionar el mensaje (Ej. pCOM_MEN_ENT_Ticket_alta). En caso de encontrarse un proceso en este campo se ejecutará en lugar del estándar.
  * ProcesoSalida : al igual que con el anterior campo, la generación del mensaje de salida a partir del mensaje interno puede ser tan simple como crear un XML con todos los datos de la tabla, o algo más complejo que implique lógica específica. Si este campo tiene un proceso se ejecutará en lugar del estándar.
  * Tabla : tabla relacionada con el mensaje.
  * TablaInner : relación directa con otra tabla para gestionar el filtrado de mensajes por aplicación. Por ejemplo, el mensaje de almacenes se filtra por delegación para enviar sólo los almacenes de la delegación 1 a la Aplicación con filtro delegación 1. Para respetar este filtro las tablas relacionadas como Almacenes_Secciones, Almacenes_Zonas o Almacenes_Ubicaciones requieren también del campo IdDelegacion que no está en la propia tabla. En estos mensajes se define un valor de TablaINNER para vincular dichas tablas con la tabla padre que sí tiene el dato (INNER JOIN Almacenes C ON O.IdAlmacen=C.IdAlmacen)
  * CondicionInner : condición que se aplica a la vinculación establecida en TablaInner (C.IdDelegacion =@IdDelegacion OR C.IdDelegacion=-1)
  * GeneraTrigger : establece si el mensaje, al activarse como tipo salida, tiene que crear un trigger dinámico que introduzca un mensaje en Mensajes_Internos cada vez que se cree, modifique o borre un registro de la tabla.
  * CondicionTrigger : se utiliza para aplicar condiciones extra dentro de los trigger generados. Ejemplo: en el mensaje de movimiento se aplica una condición extra (IdTipo <> 0) OR (IdTipo = 0 AND IdPedido IS NULL) para sólo generar mensajes de movimientos según el tipo y si no está asignado a un pedido.
  * Estandar : actualmente no se permite personalizar los mensajes y todos los mensajes son estándar.
  * Sincronizacion : se diferencia entre mensajes de comunicación estándar y mensajes de sincronización. Los mensajes de sincronización son gestionados por el servicio y la API de forma diferente, puesto que sobreentiende que los datos que gestiona están bien formados al pasarse de una base de datos de AHORA a otra base de datos de AHORA. Los mensajes que no son de sincronización están preparados para recibir datos de fuentes externas, validando tanto los tipos como otra serie de requisitos que deben de cumplir antes de entrar en el sistema.
  * Sistema : los mensajes de sistema son prioritarios y se gestionan en el servicio por encima del resto e independientemente del orden. Son mensajes como el de activación de catálogo o de propagación de la estructura de aplicaciones.
  * GestionAPI : establece si el mensaje se debe gestionar por la API. En un entorno en el que se permitiera la personalización de mensajes podría decidirse realizar el intercambio de mensajes de tabla a tabla (bases de datos intermedias) sin utilizar la API. En estos casos el valor de GestionAPI sería 0.
  * Agrupable : si se marca un mensaje como agrupable el servicio podrá unir varios mensajes en uno único, minimizando el uso de llamadas entre API’s.
  * Reintentos : número máximo de reintentos del Servicio antes de marcar como erróneo el mensaje. Un valor de 5 supondría que el servicio intentaría procesar cinco veces el mensaje en caso de error, antes de marcarlo definitivamente como estado 4 y grabar el texto de error en el campo correspondiente.
  * Activo : estado de activación del mensaje. Este valor es dependiente del propio estado de activación del catálogo.
  * IdTipoNotificacion : no está implementada la gestión de notificaciones. En el momento que se implemente, este campo definirá cómo debe de comportarse el mensaje en caso de error, notificando por email o por mensaje del ERP según la configuración establecida en la tabla Mensajes_Tipos_Notificacion.