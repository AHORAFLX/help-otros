# TPV Offline - Migración de una base de datos Offline

El presente artículo tiene como objetivo simplificar la complejidad asociada al cambio de una base de datos incluida en un entorno de comunicación offline a otro servidor o instancia dentro de un mismo equipo.

  

Parada controlada

  

Antes de migrar la base de datos a una nueva instancia o servidor es necesario pausar, de forma controlada, la comunicación offline entre todas las aplicaciones involucradas. Para ello será necesario asegurarse de una serie de puntos o, en última instancia, saber el efecto que puede tener no revisar o cumplir dichos puntos para poder subsanarlos de forma manual en pasos posteriores.

  

Primero es importante comprobar que no haya tráfico de mensajes entre Central y las Tiendas. Si en cualquiera de las tablas de mensajes (Mensajes_Entrada , Mensajes_Internos , Mensajes_Salida) hay algún registro en estado bloqueado (IdEstado = 3), al parar los servicios de todas las bases de datos podrían quedar mensajes bloqueados que no se recuperarían de forma automática al volver a iniciarlos.

  

Lo ideal es que todos los mensajes estén finalizados (IdEstado = 2) o que exista un error que haya bloqueado el proceso de sincronización de mensajes.

  

En caso de existir mensajes en estado bloqueado también se puede proceder al apagado de los servicios, sin embargo, antes de volver a reiniciarlos habrá que actualizar de forma manual en la tabla correspondiente el estado de los mismos teniendo en cuenta los siguientes puntos:

  1. Si el mensaje es de Salida: hay que revisar si existe mensaje en la tabla de Mensajes_Entrada de la aplicación destino creado a partir de este (se vinculan por CodExterno). Si no existe es que el mensaje se estaba enviando y no se ha conseguido, por tanto, hay que poner el mensaje de salida en estado 1 (Pendiente). Si existe es que el mensaje se había enviado y estaba preguntando por el estado del mismo, por tanto, hay que poner el mensaje de salida en estado 5 (Enviado) para que el servicio siga preguntando por el estado del mismo.
  2. Si el mensaje es de entrada: se estaba procesando en ese momento, en este caso habría que ponerlo en estado 1 para que se vuelva a procesar por si acaso se ha quedado a mitad de ejecutar los cambios de inserción, modificación o borrado.
  3. Si el mensaje es interno: hay que revisar si se ha creado el mensaje de salida asociado al mismo, vinculado por el campo IdDocMensajeInterno. Si no existe se pone el mensaje interno a 1 (Pendiente) para que vuelva a ser procesado; si existe, o se borra el de salida para que se vuelva a regenerar, o se pone el mensaje interno a estado 2 (Finalizado)

  

Una vez asegurado los puntos anteriores se procederá a parar los servicios asociados a AHORA Servicio y AHORA API que apunten tanto a la base de datos Central como a la base de datos de Tienda o Tiendas.

  

Posteriormente, y por seguridad, se procederá a desactivar las tareas del servicio (tanto en Central como en tienda) con un update en la tabla ServicioTarea

  

    
    

```sql
UPDATE ServicioTarea SET Activo = 0 WHERE IDTarea <> 2
```

Si no se lleva a cabo este paso y se reinstala el servicio, la propia instalación lo dejará en ejecución y comenzará a procesar los mensajes pendientes sin haber concluido todo el proceso de migración de la base de datos al nuevo servidor o instancia, dando errores por no poder alcanzar la API destino, errores que habrá que solucionar posteriormente a mano.

  

AHORA Servicio

  

Una vez parado el servicio y restaurada la base de datos en la nueva instancia o servidor hay dos opciones con AHORA Servicio :

  1. Instalar una nueva instancia (eliminando la anterior en caso de existir).
  2. Modificar el fichero de configuración de la instancia para apuntar a la nueva base de datos.

La primera opción será recomendable cuando cambiemos de servidor físico siempre que se quiera migrar también los módulos asociados a esa base de datos (AHORA Servicio , AHORA API) al nuevo servidor/equipo. Para llevarla a cabo simplemente será necesario usar AHORA Install para desplegar un nuevo servicio. Es importante, no obstante, asegurarse de que sólo haya un servicio apuntando a esa base de datos para evitar condiciones anómalas en la gestión ordenada de los mensajes.

  

La segunda opción será recomendable en un cambio de instancia dentro del mismo servidor. En este caso buscaremos el fichero de configuración del servicio y modificaremos la cadena de conexión del mismo para apuntar a la nueva instancia generada.

  

![](../../../docs_assets/images/e0kPDlK1hFwRcNLiuWo35RDAvawKUFgW_Q.png)

  

![](../../../docs_assets/images/3VErxxcjB9Wca6kIA4Io4r0U6pkbSDhsjA.png)

Una vez realizados estos cambios NO Iniciaremos el servicio de nuevo. Este paso se llevará a cabo al finalizar todo el proceso de migración.

  

AHORA API

  

Con AHORA API tenemos las mismas dos opciones que con el Servicio:

  1. Instalar una nueva instancia (eliminando la anterior en caso de existir).
  2. Modificar el fichero de configuración de la instancia para apuntar a la nueva base de datos.

De nuevo el proceso a seguir es el mismo en ambos casos, instalar con AHORA Install la nueva API, teniendo en cuenta que es probable que proponga otro número de puerto en caso de no haber desinstalado la versión anterior o de que ya esté en uso en el nuevo equipo el actual puerto de la API. 

  

En el caso de optar por modificar del fichero de configuración hay que tener en cuenta que los datos de conexión están encriptados. Si se van a seguir usando el mismo usuario y password de conexión a la base de datos no habrá ningún problema (se dejan como están), en caso de cambiar deberá reinstalar la API para que el propio proceso de instalación encripte y copie los nuevos valores en el fichero de configuración.

  

En cualquier caso, lo que sí será necesario cambiar son los valores de Server y Database por los nuevos servidores (instancia de SQL) y base de datos.

  

![](../../../docs_assets/images/VPRVnmBFJjb6t7NasUqSHXGH0OMxEXdGHg.png)

  

![](../../../docs_assets/images/nLDD7xqJdMxIAm6wkZgEBv9ofHZfGpPb3Q.png)

  

  

 * IMPORTANTE: al ser un fichero json los caracteres ”\” que suelen ser utilizados en instancias que no son la instancia por defecto, deben escaparse utilizando una segunda barra.

  

![](../../../docs_assets/images/q_-y9G_L12eKCITaTVqPG9kxjcLqt_2b-w.png)

 *

En este caso SÍ que iniciaremos los servicios de la API para poder utilizarlos con el módulo de comunicación y finalizar el proceso de migración.

  

Base de Datos

  

Una vez restaurada la base de datos es posible que sea necesario crear y asignar el usuario Ahora o usuarios que se vayan a utilizar para conectarse con AHORA Servicio o AHORA ERP.

  

El proceso, para dar de alta el usuario ahora, es muy sencillo:

  1. En la carpeta de la instancia de SQL Seguridad/Inicios de sesión, ejecutar la opción “Nuevo inicio de sesión…”

![](../../../docs_assets/images/3YWhYK9ySzWNp6SQyRjnxLKwufAfXqrz-A.png)

Una vez dentro, dar de alta el usuario con autenticación de SQL Server y la contraseña (o ausencia de ella) que se desee.

  

![](../../../docs_assets/images/V8fIdIjwtLSvOV9q-j6HCmjCFIZqd_pijw.png)

Para asignarlo a la base de datos se puede hacer también por los menús del explorador de objetos, o ejecutando el siguiente comando desde una ventana de consultas:
    
    
    sp_dropuser ‘ahora’
    GO
    
    sp_adduser ‘ahora, ‘ahora’
    GO

 * IMPORTANTE: Este comando elimina la asignación del usuario en caso de existir, y lo vincula al nuevo usuario. Si la base de datos se ha migrado de instancia o servidor seguramente ya existía un usuario Ahora asignado, usuario que no se corresponde con el creado en la nueva instancia, de ahí que sea necesario eliminarlo y volver a asignarlo para evitar errores de credenciales o usuario inexistente.

 *

Una vez asignado el usuario procederemos a la modificación de los parámetros necesarios para reactivar la comunicación tras la migración de la base de datos.

  1. Modificar los valores de la tabla Mensajes_Aplicaciones , tanto en la base de datos de Tienda como Central. Al cambiar los datos de conexión, y dependiendo de las modificaciones realizadas, habrá que reajustar los valores de esta tabla.
     1. Servidor : nuevo nombre del servidor (@@SERVERNAME)
     2. BD : nuevo nombre de la base de datos, si ha cambiado. (DB_NAME())
     3. APIURL : la nueva URL de la API en caso de reinstalarla a otro equipo, IP o de que cambie el puerto.
     4. APIToken : hay que regenerar el Token para asegurase de que funcione correctamente. Se puede hacer desde el módulo de comunicación de Techfun u obteniendo un token desde el swagger asociado a la API ([Revisar documentación de la API](https://ahora.freshdesk.com/support/solutions/154000119341)) y actualizando el campo de la tabla con el valor devuelto.
     5. APIUser : será el mismo si no cambia el usuario de base de datos o se deberá añadir desde el módulo de Comunicación.
     6. APIPassword : igual a anterior.
  2. Sólo cuando se migra la base de datos de Central : modificar el parámetro API_URL con la URL de la API en caso de reinstalarla a otro equipo, otra IP o de que cambie el puerto. Este parámetro es el que utiliza el Módulo de Comunicación para conectarse a la API y recuperar el organigrama del entorno Offline. Es decir, si solo se está migrando la tienda no es necesario modificar dicho parámetro.

Puesto que los cambios de esta tabla se propagan con mensajes, pero los servicios y tareas asociadas están parados e inactivos, es recomendable actualizar los valores de todas las aplicaciones en todas las bases de datos de forma manual, es decir:

  

1\. Ejecutar en la nueva instancia/base de datos la consulta 

  

    
    

```sql
SELECT @@SERVERNAME, DB_NAME()
```

2\. Con los valores devueltos se construye el update de la tabla para el IdAplicacion de esa base de datos. Lo normal es que el IdAplicacion 1 se use para Central y el resto para tiendas, por tanto, si se tiene una única tienda y se está migrando la base de datos de la tienda, la consulta quedaría algo similar a esto, donde NombreServidor y NombreBD hay que sustituirlo por el resultado de la consulta anterior.
    
    

```sql
UPDATE Mensajes_Aplicaciones SET Servidor = NombreServidor', BD = 'NombreBD' WHERE IdAplicacion = 2
```

3\. Al anterior update habría que añadirle, en caso de cambio, el nuevo valor de APIURL.

  

  

    
    

```sql
UPDATE Mensajes_Aplicaciones SET Servidor = 'NNombreServidor', BD = 'NombreBD', APIURL = 'HTTPS://NUEVOSERVER:NUEVOPUERTO/api' WHERE IdAplicacion = 2
```

4\. Se ejecuta el anterior update en todas las bases de datos que estén involucradas en el proceso de comunicación (como mínimo en Central y en la propia Tienda si se migra una base de datos de tienda)

  

El resto de valores modificables de esta tabla (APIToken , APIUser , APIPassword) hay que resetearlos desde el propio Módulo de Comunicación , entrando a editar la aplicación de Central y la aplicación de Tienda. Pulsando sobre el nodo que representa a la aplicación entraremos en la ventana de configuración. En esta ventana, volviendo a introducir el usuario y la contraseña, al guardar se almacenarán dichos datos encriptados en la tabla. 

  

Este proceso, que se lleva a cabo en Central, no se migrará a la Tienda hasta que se vuelva a reactivar la comunicación, por tanto es recomendable propagar los datos de la tabla de SQL en la base de datos de la Tienda de forma manual para asegurarse que la puesta en marcha del offline tiene los valores correctos desde el inicio.

![](../../../docs_assets/images/E49KzKn-wcr8Ay3_fhoIfJW9RXlkfoU_dw.png)

  

 * IMPORTANTE: Se ha detectado que el proceso de regeneración de usario/contraseña desde el Módulo de Comunicación en la API de Tienda no funciona correctamente. Hasta que se solucione (la ventana no se cierra al darle a guardar y no da mensajes de error, pero tampoco refresca los mensajes de comunicación) la única opción es crear el Token desde Swagger y actualizarlo, también de forma manual, en la tabla de Mensajes_Aplicaciones en las bases de datos implicadas (Central y/o tiendas)

 * Reinicio

  

Llegado a este punto queda una serie de pasos para iniciar el proceso de comunicación nuevamente:

  1. Activar los servicios de comunicación tanto de Central como de Tienda.

  

         

```sql
UPDATE ServicioTarea SET Activo = 1 WHERE IDTarea <> 2

  

  2. Iniciar AHORA Servicio tanto de Central como de Tienda.

  

entrando en el Módulo de Comunicación ya debería verse el paso normal de mensajes entre las aplicaciones, en caso contrario hay que revisar los siguientes datos:

  * El usuario y la contraseña utilizados por el servicio para conectarse a la API remota, valores incluidos en la tabla Mensajes_Aplicaciones, pueden no ser los correctos. Si se vuelve a regenerar en Central y no se está regenerando correctamente en la tienda, habría que actualizar los datos en la tabla copiando los mismo valores encriptados en los campos del registro del IdAplicacion de Central (suponiendo que se esté usando el mismo usuario y contraseña en ambas aplicaciones). Es posible, no obstante, usar la utilidad directa de encriptación pública en la propia API. Una llamada en Chrome con la siguiente URL devolverá un mensaje con la cadena encriptada.  
<https://SERVIDOR:PUERTO/api/utils/Encriptar?CadenaAEncriptar>.  
En este caso hay que tener cuidado con los caracteres reservados por el protocolo HTTP, siendo necesario modificar dichos caracteres de forma manual por el valor equivalente incluidos en la ayuda de la API 
  * El Token de tienda de la tabla Mensajes_Aplicaciones de Central no es correcto y el servicio no es capaz de conectar con la API remota. Aunque el servicio teóricamente regenera el Token, es probable que en una primera instancia no sea capaz y haya que hacerlo manualmente actualizando el valor de la tabla por el resultado de loguearse en swagger.
```