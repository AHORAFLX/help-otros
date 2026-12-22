# TPV - CONECTIVIDAD - Balanzas

Con el objetivo de ampliar el área de conectividad de AHORA TPV, desde la versión 4.4.2200, se implementa la funcionalidad de conectar el dispositivo balanza. Desde la versión 4.4.2300 hotfix 32 se amplía la funcionalidad para poder trabajar con secciones y con balanzas concretas de Dibal y scale connector.

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 50.0000%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043270906826" src="../../../docs_assets/images/Et1vKTBHj7nq9y1xqDqe64z1UZCXG8aAew.png" style='box-sizing: border-box; border: 0px; vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto; display: block; float: none; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: auto;'/></td><td dir="ltr" style="width: 50.0000%;"><img class="fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043270906878" src="../../../docs_assets/images/L2iSasjk-2xwRWYzL4yPU6j6MZrKOtlDCw.png" style='box-sizing: border-box; border: 0px; vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: auto;'/> </td></tr></tbody></table>

 

  

NOTA:

En principio, cualquier báscula con interface RS232 y que soporte alguno de los protocolos de AHORA TPV(ver en la creación de básculas) debería ser compatible. No obstante, según se vayan conociendo otras marcas, se ampliará una lista de dispositivos recomendados. Las marcas utilizadas para realizar pruebas han sido las siguientes:

  * EPELSA: modelo 'Minerva'(puerto serie).
  * DIBAL: modelos G-305 (puerto serie) y CS-1200 (scale connector). 

  

TABLA DE CONTENIDOS

  * Conexión y encendido de la balanza
  * Configuración en TPV
  * Mantenimiento de secciones
  * Alta de nueva balanza
  * Modificar balanza
  * Seleccionar Balanza
  * Eliminar Balanza
  * Pesaje durante la venta
  * Pesaje directo
  * Configuración de modelos específicos de balanzas

  

#### Conexión y encendido de la balanza

  

Conectamos la balanza al PC con el cable (cable de serie al puerto COM RS232) y la encendemos.

Iniciamos también el PC o TPV y abrimos la aplicación AHORA TPV si no está iniciada.

  

#### Configuración en TPV

  

Ahora solo queda configurar el software TPV para recibir e interpretar los datos que provienen de la balanza, accede al menú de configuración de balanzas desde el menú de la aplicación -> Pestaña configuración -> Balanza.

  

En este menú podremos realizar cinco procesos:

<table class="fr-no-borders" style="width: 95%; margin-right: calc(5%);"><tbody><tr><td dir="ltr" style="width: 44.3593%;"><img class="fr-fic fr-fil fr-dib" data-attachment="[object Object]" data-id="2043201595961" src="../../../docs_assets/images/aCTpWwqcDmnLP8xCvfGHaYmQZrHt23-9Jw.png" style="width: auto;"/></td><td style="width: 55.6407%;"><ul style="margin-left: 47px;"><li style="margin-bottom: 8pt;"><span style="color: rgb(0, 0, 0);">Nueva balanza: para agregar una nueva configuración al sistema.</span></li><li style="margin-bottom: 8pt;"><span style="color: rgb(0, 0, 0);">Modificar balanza: donde podremos modificar la configuración guardada anteriormente.</span></li><li style="margin-bottom: 8pt;"><span dir="ltr" style="color: rgb(0, 0, 0);">Selección de balanza: donde podremos elegir con que configuración de balanza va a trabajar el TPV.</span></li><li style="margin-bottom: 8pt;"><span dir="ltr" style="color: rgb(0, 0, 0);">Eliminar balanza: donde podremos eliminar  la configuración guardada anteriormente.</span></li><li style="margin-bottom: 8pt;"><span dir="ltr"><font dir="ltr">Mantenimiento de secciones: donde debemos establecer qué familias y/o artículos se asignarán a cada sección para ser establecidas, posteriormente, a las balanzas. Disponible desde la versión 4.4.2300 h 32</font></span></li></ul><br/></td></tr></tbody></table>

 

  

#### Mantenimiento de secciones

  

Una sección es la agrupación de familias y/o artículos que se asignarán a cada una de las balanzas del entorno.

Esta opción está disponible desde la versión 4.4.2300 hotfix 32. Las versiones previas no tenían secciones de balanzas. 

 * IMPORTANTE : Antes de configurar la balanza es necesario establecer las secciones dentro de la tienda. 

 *

Para ello, pulsaremos en el icono Mantenimiento de secciones del menú balanzas.

  

![](../../docs_assets/images/MdwouPsGXTBwrFzLrPKycr0jKNxuo_NoJw.png)

En primer lugar, debemos crear tantas secciones como necesitemos. En la pestaña Edición de secciones pulsaremos el botón + y, tras rellenar los datos necesarios, pulsaremos el botón guardar. Si lo que queremos es modificar o eliminar una sección ya existente, la seleccionaremos de la lista desplegable y después de haber cambiado los datos pulsaremos guardar o, directamente, pulsaremos eliminar si queremos borrarla. Es importante tener en cuenta que no podemos eliminar secciones que estén asociadas a balanzas, recibiendo un mensaje del TPV si intentamos realizar esta acción.

  

![](../../docs_assets/images/98ognAA-9sGLwMlO96YqgPJAwXFaZmqvqw.png)

  

Una vez creada la sección, debemos indicar qué familias de último nivel y/o artículos van a poder ser pesados en dicha balanza. Para ello, seleccionaremos la pestaña Asignación de secciones:

  

![](../../docs_assets/images/7qIYVQAf6q9Lz7-M8dORmGWOKgaxJc32bQ.png)

  

Tras seleccionar la sección a la que le queremos asignar familias o artículos, pulsaremos en familias o artículos, según sean nuestras necesidades. En la pestaña de familias, podremos vincular familias enteras a la sección, y en la pestaña artículos, se pueden añadir artículos sueltos. Es importante recalcar que, tras seleccionar las familias y/o artículos, éstos subirán al principio de la lista, quedando fijados para que el usuario localice rápidamente los registros marcados.

  

![](../../docs_assets/images/go1gGgdUFMfzTifllatXq-YJtuO33X-0Mw.png)

Para hacer efectiva la asignación marcada, debemos pulsar el botón 'Asignar'

En último lugar, para comprobar qué familias y artículos están asociados a la sección, pulsaremos en la pestaña Administración de sección

  

![](../../docs_assets/images/KG85UdF233RdWj576_wUInwyvFO9Rmv2tQ.png)

  

Igual que en la pestaña anterior, los registros seleccionados se quedan fijos en la parte superior de la tabla. Si deseamos eliminar algunos, bastará con seleccionarlos y pulsar en el botón 'Eliminar seleccionados'. 

#### Alta de nueva balanza

Cada balanza se configurará directamente desde la caja a la que se vaya a vincular.

Para dar de alta una nueva balanza, accede al menú de configuración y despliega el menú de “Balanza”, a continuación, pulsa sobre el botón “Nueva balanza”. Esto mostrará la siguiente ventana, en la que debemos seleccionar qué tipo de balanza queremos añadir:

  

![](../../docs_assets/images/eP19g6mZNUBgOObR-XonKS3i4eCDKJAMdQ.png)

  

  

  * SERIE RS232 : Se trata de balanzas que se comunican por el puerto com. Aparece ya establecida la configuración estándar de un puerto serie, tan solo tendremos que definir los siguientes campos:
    * El puerto COM al que nos conectaremos
    * El parámetro de lectura en caso de que la balanza lo requiera. Únicamente si se selecciona sin Protocolo. 
    * Descripción con la cual más tarde identificaremos la balanza.
    * El inicio y fin de la trama de peso, los cuales representan en que carácter de la cadena de lectura de la balanza empieza y termina la sección correspondiente al peso. Únicamente si se selecciona sin Protocolo. 
    * Protocolo: Se puede elegir entre las tres opciones disponibles (Sin protocolo, Protocolo $, Protocolo TISA). Se trata de protocolos estándares de balanzas de puerto serie, viene definido por la propia balanza, aunque pueden soportar más de uno. Esto se consultará en la documentación de la balanza física. Sin protocolo es similar al $, se le puede enviar cualquier parámetro de lectura e indicar una trama de inicio y fin. 
      * Sin protocolo: Para balanzas solo peso. Permiten cambiar el carácter de parámetro de lectura y las tramas de inicio y fin.
      * Prococolo $: Para balanzas solo peso. No es necesario indicar el parámetro de lectura ni las tramas.
      * Protocolo TISA (sin decimales): Para balanzas peso/importe. importe.  No es necesario indicar el parámetro de lectura ni las tramas. En caso de tener la balanza configurada con el protocolo TISA con decimales, las lecturas darán error de forma aleatoria devolviendo el peso en algunos artículos y en otros no.
  * DIBAL SCALECONECTOR: Disponible desde la versión 4.4.2300 h 32. La aplicación _scale conector_ debe estar instalada en la red de forma accesible y configurada para conectar con la balanza de Dibal. Es necesario que ScaleConnector se encuentre en ejecución y, preferiblemente, en el equipo local de la balanza. En este caso, debemos indicar los siguientes campos:
    * IP: Dirección IP de la balanza
    * Puerto: Puerto por el que accederemos a la balanza.
  * IPESA: Disponible desde la versión 5.0.0 h XX. El equipo debe tener acceso a un ejecutable del programa de IPESA "IpesaDisplay", cuya ruta habrá que colocar en la configuración de la balanza IPESA, siendo recomendable que este sea local. Teniendo la balanza debidamente configurada, el programa iniciará por sí solo al entrar en la TPV.
    * Ruta: La ruta absoluta del archivo "IpesaDisplayStart.exe".

 * NOTA: Consulta los siguientes artículos para ampliar información sobre las características y uso de cada una de las balanzas:

[TPV - CONECTIVIDAD - Características DIBAL Scale conector ](TPV%20-%20CONECTIVIDAD%20-%20Características%20DIBAL%20CS1200.md)

 *

En ambos casos, debemos indicar:

  * Selector de secciones: seleccionar de la lista desplegable
  * Activa: si la balanza va a estar activa. Para establecer la balanza como la balanza de trabajo (la que utilizaremos) es necesario activar este botón.   

Para finalizar, pulsaremos en el botón guardar. Si se guarda la balanza correctamente, se informará de la siguiente forma. En caso contrario, saldrá un mensaje con el dato que falta.

  

![](../../docs_assets/images/ECoU5oHR4x4tKVbSkgb2nHutwxH5K4PfHg.png)

  

Tras guardar la balanza, si está activa, intentará conectar con ella. Si lo logra, lo indicará con el siguiente mensaje:

  

![](../../docs_assets/images/2YCBU1mANlfz3TqiCZl3rDnzQWyP7lvv6A.png)

  

Si hay algún problema con la conexión, saldrá un mensaje notificándolo:

  

![](../../docs_assets/images/vmWJBvZts1jOJy7eDovAk4fyHFttR2E5Ag.png)

 * NOTA : 

En caso de no recibir dato alguno es probable que el puerto no sea correcto por lo que, si no sabemos con exactitud el puerto, podemos revisarlo en el administrador de dispositivos de Windows.

 *

Para acceder al administrador de dispositivos de Windows, hay que abrir el panel de control o realizar una búsqueda rápida de “administrador de dispositivos” desde la barra de búsqueda de Windows (1) , pulsar sobre el resultado (2) y buscar Puertos (COM) en el listado de dispositivos (3).![](../../docs_assets/images/WC-SN453Vd8mXrlVkPLcPxjeIYqHLvQjzg.png)  

  

Para restaurar los valores preestablecidos, pulsar el botón “Restaurar valores”, de esta forma se eliminará cualquier valor que se haya escrito volviendo a su estado original, a excepción de los campos descripción y puertos.

  

#### Modificar balanza

Para modificar una balanza pulsar sobre la opción “Modificar balanza” del menú balanzas.

![](../../docs_assets/images/rA7iGkV0FewZUrfPpUSm0TryuJILjZaxXw.png)

  

Se abre automáticamente la ventana con el listado de balanzas si las hay.

  

![](../../docs_assets/images/Ynkf88s_tcngiOZESY3uO7QhNKW0nwsT6w.png)

  

  

Las opciones de esta ventana permiten:

  * Ordenar los resultados , pulsando sobre el nombre de la columna que se quiera ordenar.
  * Mostrar los datos paginados utilizando el paginador ubicado en la parte inferior derecha.
  * Búsqueda por columnas, posicionando el cursor sobre la columna en la que se quiere buscar y escribiendo el filtro deseado.

  

![](../../docs_assets/images/ECBW1o4hLlQwATQnVb206R-41f16-R7G7w.png)

  

Selecciona una balanza del listado haciendo doble clic sobre la línea para editar sus valores de configuración. 

Se abre la ventana de modificación de balanza.

![](../../docs_assets/images/1Sh-UGW-LgSf5HbC5JObzRa7VnEWjE28lg.png)

  

Si el puerto no se ha establecido correctamente, una notificación nos lo habrá informado en el paso anterior de comprobación, se puede desplegar el campo “Puerto” indicado con un marco naranja y se visualiza en que puerto se ha conectado el dispositivo. Esta información la recibe el software TPV del sistema mediante la comunicación interna.

![](../../docs_assets/images/QwmLUhENzbIvXUJzDPw-ZovgQuTxApWF2Q.png)

  

#### Seleccionar Balanza

  

Para seleccionar una balanza, pulsar sobre la opción de menú 'Selección de balanza', que se encuentra tanto en el menú Caja como en el menú Configuración

  

<table style="width: 100%; border: 0px;"><tbody><tr><td style="width: 50%; border: 0px; vertical-align: top;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043201012323" src="../../../docs_assets/images/70-5vxmClccIOhhFeFqhfqrJEBn-vtepnQ.png" style="width: auto;"/></td><td dir="ltr" style="width: 50.0000%; border: 0px;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043201597234" src="../../../docs_assets/images/bGOhQAuDWESXggcph9roMirGuqA0r8w0Rg.png" style="width: auto;"/></td></tr></tbody></table>

 

  

  

En la selección de balanza se abre una ventana con un desplegable, en la que aparecen las configuraciones guardadas para esa caja. En este selector se puede establecer la balanza activa de la caja, o desactivar (versión 4.4.2400.92 o superiores) la existente si se opta por el valor "Sin selección"

  

![](../../docs_assets/images/zoiOUOcwqiari59BHTDRf-gotxRfiQ4Jzg.png)

  

 * NOTA : En caso de avería de la balanza, para poder insertar artículos asociados a una sección de pesaje, será necesario desactivar la balanza asociada a la caja. Los artículos pesables sólo pueden obtener la cantidad a través de la balanza. La desactivación de la balanza tendrá como efecto tomar los artículos como normales (no pesables), permitiendo la edición del campo cantidad en la ventana de inserción y edición de línea de ticket.

  

Hasta la versión 4.4.2400.92 , para desactivar la balanza era necesario entrar como administrador en el mantenimiento de balanzas y desmarcar el check "activo" de la balanza activa. A partir de esta versión se puede llevar a cabo la desactivación desde el selector de balanzas accesible por cualquier usuario.

 *

#### Eliminar Balanza

Para eliminar una balanza, pulsar sobre la opción de menú “Eliminar balanzas”.

  

![](../../docs_assets/images/yxVU_eUsQverBWYlJFcpU0-QwQ9C6-OBOg.png)

  

Se abre la ventana de búsqueda de balanzas, seleccionar la balanza a eliminar mediante doble click.

  

![](../../docs_assets/images/cphvTd_tlSvOQ7KDAauGpIlTmCju4QUOqg.png)

El sistema nos preguntará si estamos seguros de la eliminación de la balanza, al pulsar “SI”, se llevará a cabo el proceso de eliminación.

![](../../docs_assets/images/C3ujpmwNYT99V3GBKY47IivJXKG_dYk0uA.png)

Recibimos la notificación del sistema como que la balanza ha sido eliminada correctamente y recordándonos que nos hemos quedado sin balanza activa.

  

![](../../docs_assets/images/1FmpdCj3GeGg4uweeALW4LFwMg3tfpAVqA.png)

#### Pesaje durante la venta

Después de haber configurado la balanza o balanzas en nuestra TPV, solo queda comenzar a utilizar el dispositivo pesando los artículos que requieran ser pesados durante la venta.

Para ello, crear un nuevo ticket, buscar y seleccionar el artículo a pesar y una vez se abre la pantalla de inserción del artículo, pulsar sobre el botón “Pesar” .

  
![](../../docs_assets/images/kxFL1K0GqkUpSevz4mRm0ropiHi2VqouVg.png)  

En aquellos artículos que trabajen con lotes, el pesaje se hace desde la propia línea del Lote para permitir la introducción rápida del mismo en el lote correcto.

  

![](../../docs_assets/images/zkCv377B5johLd5WMnuvSTDKLWW4NrEDog.png)

  

  

Según el tipo de balanza, el peso se encontrará o no estabilizado. Lo ideal es que el empleado se asegure antes de pulsar el botón Pesar.

  

En versiones anteriores a la 4.4.2300 hotfix 32, era importante tener en cuenta que el pesaje es un evento de apertura de comunicación con la balanza, es decir, cuando se pulsa el botón "Pesar" la TPV está continuamente escuchando la balanza y propagando las variaciones de peso de forma directa, de forma que el empleado no tiene por qué esperarse a que el peso se estabilice en la balanza para darle al botón. Para dejar de pesar simplemente hay que pulsar sobre el mismo botón (cierra la conexión) o insertar la línea. Esto queda obsoleto con el la versión citada.

 * NOTAS:

Desde la v.4.4.2200.3 para visualizar este botón es necesario tener activado el parámetro indicado en la configuración, además de tener dada de alta una balanza como mínimo en la caja.

  

Desde la v.4.4.2200.32. además es necesario que la caja activa tenga ese artículo o su familia en la sección definida. Si la balanza se creó antes de actualizar a dicho hotfix y no se le ha asignado una sección, saldrá el botón de pesar en todos los artículos hasta que se defina la sección.

 *

  

Una vez añadido el peso del artículo en el campo cantidad de la ventana de inserción del artículo, es posible editar la línea y pesar de nuevo el artículo o artículos.

![](../../docs_assets/images/nOEbBpLI2d5hFBiZUhlXxaakxOffqbTeHw.png)

  

#### Pesaje directo

  

En la versión 4.4.2400.96 se añade una nueva funcionalidad de peso directo. En aquellos casos en los que se trabaje con la inserción directa de líneas, al introducir en el ticket un artículo asociado a una sección de balanza, y siempre que en la balanza esté el artículo con peso estable (mayor a cero), se llevará a cabo la inserción directa del artículo con el peso de la balanza en el campo cantidad.

  

Hasta esta versión, cada vez que se insertaba un artículo de balanza, se abría la ventana de inserción y se debía pulsar sobre el botón Pesar para capturar el peso e insertarlo en la línea.

  

Esta funcionalidad es aplicable a los siguientes elementos de la TPV:

  * Combo de artículos de la ventana principal del entorno.
  * Buscador de artículos del entorno estándar.
  * Selector de artículos del buscador de familias del entorno táctil (Botones con fotos del artículo)

  

![](../../docs_assets/images/1TYNdsfrcUuweW4Kzbkvefnqpz4JQIqOyQ.png)

  

![](../../docs_assets/images/2JNBbyVnp52pv2HXIcK-tmm8GNtb0owCTQ.png)

  

Esta gestión no se ha añadido en los siguientes casos:

  * Campo Código de Barras: la lectura de un código de barras, aunque esté habilitada la inserción directa, si el artículo leído es pesable, siempre abrirá la ventana de inserción y será necesario pulsar el botón de pesaje.
  * Artículo pesables con lotes: es el usuario el que, en la ventana de inserción, debe pulsar el botón de Pesar situado junto al lote concreto.
  * Cuando la cantidad de la balanza es cero. Si no hay peso en la balanza siempre se abrirá la ventana de inserción de línea para posibilitar al usuario poner el peso tras la lectura y pulsar el botón dentro de esta pantalla.

  

También se ha incluido una gestión avanzada de errores. De esta forma, si por algún motivo la TPV es incapaz de conectar con la balanza, se mostrará un error bloqueante avisando al usuario para que solucione el error de conexión o elimine la selección de la balanza con el fin de permitir insertar los artículos añadiendo el peso manualmente.

  

![](../../docs_assets/images/8FeoOVWojge11zD4usyHM3-ROlOH19Ciog.png)

  

#### Configuración de modelos específicos de balanzas

  

Las balanzas requerirán ser configuradas para su uso en la TPV, las configuraciones de modelos específicos que conocemos son las siguientes:

  

<table style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 33.3333%; text-align: center;"><strong>Balanza</strong></td><td dir="ltr" style="width: 33.3333%; text-align: center;"><strong dir="ltr">Protocolo RS232</strong></td><td dir="ltr" style="width: 33.3333%; text-align: center;"><strong>Protocolo en TPV</strong></td></tr><tr><td dir="ltr" style="width: 33.3333%;">Epelsa MARTE 10 MF</td><td dir="ltr" style="width: 33.3333%;">TPV 0 TYPE B</td><td dir="ltr" style="width: 33.3333%;">Protocolo $</td></tr><tr><td dir="ltr" style="width: 33.3333%;">Epelsa 56-PPI</td><td dir="ltr" style="width: 33.3333%;">B-1</td><td dir="ltr" style="width: 33.3333%;">Protocolo $</td></tr></tbody></table>

 

 * NOTAS:

La configuración del "Protocolo RS232" deberá hacerse sobre la balanza, y la forma de aplicar los cambios estará detallada en su manual.

 *