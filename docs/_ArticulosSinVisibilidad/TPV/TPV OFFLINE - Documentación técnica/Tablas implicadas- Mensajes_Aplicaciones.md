# Tablas implicadas: Mensajes_Aplicaciones

Es la tabla donde se definen los nodos que actuarán en los procesos de comunicación. Existirá un registro por cada base de datos implicada, respetándose siempre el registro con ID a 0 como interno. Habrá, como mínimo, un nodo que identifique a Central y uno nodo que identifique a la Tienda. En caso de interconectar varias tiendas o TPV’s, cada uno de estos tendrá su propio registro.

  

  

![](../../../docs_assets/images/g8YI4BFs5soEJPH2AxYvw25G0cNN-PzsjQ.png)

  

Los campos de la tabla son:

  * IdAplicación : clave primaria e identificador único del nodo.
  * Descrip : descripción del nodo que aparecerá en la interfaz de Techfun para identificar el nodo.
  * Servidor : nombre del servidor de base de datos del nodo. Dicho nombre debe coincidir con el resultado de la instrucción SELECT @@SERVERNAME ejecutada en la base de datos correspondiente. Durante el proceso de despliegue desde el módulo de comunicación de Techfun se realiza una llamada a la API destino preguntando por estos valores, de forma que el usuario no tiene por qué conocerlos de antemano.
  * BD : nombre de la base de datos del nodo. Dicho nombre debe coincidir con el resultado de la instrucción SELECT DB_NAME() ejecutada en la base de datos correspondientes. Al igual que el Servidor, este dato se obtiene directamente de la API.
  * APIURL : dirección de la API que da acceso a la base de datos. Esta URL debe estar bien formada siguiendo el patrón <HTTPS://Servidor_o_IP:8080/api>. La URL siempre será HTTPS y siempre debe contener el sufijo “/api”.
  * APIToken : como medida de seguridad la API requiere de un token de acceso que se debe de suministrar en cada llamada a la misma. Este Token es suministrado por el Módulo de Comunicación incluido en Techfun y gestionado y renovado por AHORA Servicio.
  * APIUser : usuario de conexión para autenticarse con la API y recibir el Token. El usuario debe de estar mapeado a un empleado de la tabla Empleados_Datos. Este usuario se usará para aplicar los correspondientes permisos de acceso a objetos gestionados por el ERP y la base de datos. El usuario aparecerá encriptado en la tabla y sólo es posible añadirlo desde el Módulo de Comunicación incluido en Techfun.
  * APIPassword : contraseña del usuario APIUser. La contraseña se encripta y gestiona desde el Módulo de Comunicación incluido en Techfun.
  * CampoFiltro : campo utilizado como filtro para distribuir la información desde central a las tiendas. En el entorno de TPVOffline, el valor es @IdDelegacion por defecto y no se debe de cambiar. A partir de este campo se pasarán los datos específicos de una determinada delegación sólo a la aplicación que tenga dicho valor en ValorFiltro. Ejemplo: si la Tienda 1 es la delegación 1, al crear un empleado en la delegación 2 no se propagará a la Tienda 1, mientras que si se crea un empleado sin delegación se pasará a todas las tiendas.
  * ValorFiltro : el valor de CampoFiltro asociado al nodo.
  * ComunicacionSincrona : en el entorno de TPVOffline la comunicación SIEMPRE DEBE DE SER SÍNCRONA. No debe de cambiarse este valor puesto que activará la cualidad asincrónica de AHORA Servicio, recuperando y procesando todos los mensajes pendientes en hilos asíncronos. En un entorno controlado es necesario respetar la sincronía puesto que muchos de los mensajes pueden ser interdependientes. Ejemplo: Si damos de alta una nueva familia y posteriormente damos de alta un artículo asociado a dicha familia, en un entorno asíncrono podría llegar antes el mensaje del alta del artículo y daría error por no existir la familia.
  * Activo : se puede activar y desactivar nodos para arrancar o parar la generación y envío de mensajes. No obstante, no es recomendable hacerlo puesto que no existe un log de acciones no sincronizadas y se podrían perder cambios importantes dejando desincronizados los diferentes nodos. Es decir, la activación posterior no envía los mensajes generados desde la desactivación porque no se generaría ningún mensaje.