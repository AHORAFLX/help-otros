# TPV Offline - Configuración y despliegue

El módulo de comunicación se activa desde el apartado “Configuración de módulos de Techfun” incluido en el menú de configuración del ERP. 

A diferencia de otros módulos o aplicaciones a integrar, en el caso del módulo de comunicación, se debe dejar según viene establecido de forma estándar, en el ejemplo se muestra cómo debe llamarse el módulo en el campoLink. Por defecto, el módulo de comunicación no tiene asignado grupo de seguridad. Para poder visualizarlo, es necesario indicarlo.

![](../../../docs_assets/images/dz_0esfBkoKQwXUXNamtlMG1cgU2xiK-OQ.png)

  

 * NOTA:

Si quieres saber cómo integrar aplicaciones en Techfun o aplicar los grupos de seguridad, consulta el siguiente enlace.

 *

Una vez asignado el grupo de seguridad, y tras recargar el entorno pulsando en el logo de AHORA situado en la parte superior izquierda del ERP Techfun, aparece un nuevo nodo en la barra de menú lateral que da acceso al módulo de comunicación.

![](../../../docs_assets/images/Mlpr50wAqvznrVDWAho0DH7OmAzHw_mMpA.png)

Al pulsar sobre el icono resaltado en naranja en la imagen anterior, se abre en una nueva pestaña el módulo de comunicación. 

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 8.9235%; vertical-align: top;"><img class="fr-fil fr-dib" data-attachment="[object Object]" data-id="2043069120842" src="../../../../docs_assets/images/6SA0rOUbOJvq_JMLjYaKhHOiPiLDZXqJHg.png" style="box-sizing: border-box; border: 0px; max-width: 100%; cursor: pointer; text-align: left; color: rgb(0, 0, 0); font-family: Tahoma, Geneva, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 34px;"/></td><td style="width: 91.0765%;"><p style="margin-left: 0cm; text-align: left; line-height: 115%; font-size: 15px; font-family: Calibri, sans-serif; margin-bottom: 10pt;"><span style="font-family: Tahoma,Geneva,sans-serif;"><span style="font-size: 13px;"><span style="font-size: 13px;"><span style="font-family: Tahoma,Geneva,sans-serif;">El primer paso es crear la Central. Se pulsa sobre el nodo de menú Crear Central.</span></span></span></span></p></td></tr></tbody></table>

 

![](../../../docs_assets/images/TtY2DKnufTwr0iPhP53kQPUHIMzj-uivmg.png)

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 8.9235%;"><img class="fr-fil fr-dib" data-attachment="[object Object]" data-id="2043069121806" src="../../../../docs_assets/images/kRAquDM36AAtCG6OTkUVBbUf-Bqf8F2FbQ.png" style="width: 34px;"/></td><td style="width: 91.0765%;"><p style="margin-left: 0cm; text-align: left; line-height: 115%; font-size: 15px; font-family: Calibri, sans-serif; margin-bottom: 10pt;"><span style="font-family: Tahoma,Geneva,sans-serif;"><span style="font-size: 13px;">El siguiente paso del proceso de configuración es la creación del nodo asociado a la base de datos <strong>Central</strong>.</span></span></p></td></tr></tbody></table>

 

![](../../../docs_assets/images/pnh2iBmlrHyQiKgn9fGeQ1MaiVl2i_s5YQ.png)  

Los datos necesarios para la creación del nodo Central y de cualquier otro nodo de tienda, son los siguientes:

<table class="fr-no-borders" style="width: 100%; margin-left: calc(0%);"><tbody><tr><td style="width: 18.9615%; text-align: left; vertical-align: top;"><div style="text-align: left;"><span style="color: rgb(44, 130, 201);"><strong>Descripción:</strong></span></div></td><td style="width: 80.9118%;">Etiqueta descriptiva para identificar de forma visual el nodo.</td></tr><tr><td style="width: 18.9615%; vertical-align: top;"><span style="color: rgb(44, 130, 201);"><strong>URL de API:</strong></span></td><td style="width: 80.9118%;">Cada nodo requiere de una API sobre la que se pedirá información del estado de la comunicación, y sobre la que se enviarán las acciones necesarias. Esta API debe de estar previamente instalada y configurada utilizando AHORA Install. LA API debe informarse de la siguiente manera. Ej. <strong><span style="color: rgb(44, 130, 201);"><a href="HTTPS://pc_XXX:8080/API" rel="noreferrer">HTTPS://pc_XXX:8080/API</a></span></strong></td></tr><tr><td style="width: 18.9615%; vertical-align: top;"><span style="color: rgb(44, 130, 201);"><strong>Usuario:</strong></span></td><td style="width: 80.9118%;"><p>Usuario de conexión a la API. Este usuario debe de ser un empleado definido en la base de datos del nodo. En entornos de DEMO se puede utilizar el usuario Ahora.</p><br/></td></tr><tr><td style="width: 18.9615%; vertical-align: top;"><span style="color: rgb(44, 130, 201);"><strong>Contraseña:</strong></span></td><td style="width: 80.9118%;">Password del usuario. En entornos de DEMO el usuario Ahora no tiene contraseña.</td></tr><tr><td style="width: 18.9615%; vertical-align: top;"><span style='color: rgb(44, 130, 201); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; float: none; display: inline !important;'><strong>IdDelegación:</strong></span><span style="color: rgb(44, 130, 201);"><strong> </strong></span></td><td style="width: 80.9118%;"><p>La delegación del nodo. Esta delegación se utiliza para filtrar los datos dependientes de la delegación, de forma que el sistema de comunicación sólo enviará datos específicos (por ejemplo, los empleados) al nodo asignado a dicha delegación.</p></td></tr><tr><td style="width: 18.9615%; vertical-align: top;"><span style="color: rgb(44, 130, 201);"><strong>Comunicación síncrona:</strong></span></td><td style="width: 80.9118%;">En un entorno de TPV Offline la comunicación siempre será síncrona, es decir, se enviarán los mensajes en el orden de generación y no se procesará ninguno posterior a un mensaje fallido. De esta forma garantizamos en todo momento la coherencia de los datos.</td></tr><tr><td style="width: 18.9615%; vertical-align: top;"><span style='color: rgb(44, 130, 201); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; float: none; display: inline !important;'><strong>Relación de comunicación bidireccional:</strong></span></td><td style="width: 80.9118%;">En un entorno de TPV Offline la comunicación siempre es bidireccional. Los datos maestros (artículos, clientes, proveedores…) se pasan en dirección Central-Tienda, y los datos de apertura, tickets, movimientos y cierres se comunican con dirección Tienda-Central.</td></tr></tbody></table>

 

  

  

Una vez completados los datos, pulsa guardar y sale una notificación en la parte inferior derecha informando de que el nodo ha sido creado correctamente.

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 74.0312%;"><img class="fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043069132497" src="../../../../docs_assets/images/2K3i0l1PSHWmIbOXE_NJAUH6KH9B9f4FcQ.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); max-width: 100%; cursor: pointer; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 522px;'/></td><td style="width: 25.8421%;"><img class="fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043069132543" src="../../../../docs_assets/images/x1sLOSwGlEl_AOvtXd5mQSMr6ykvq-tgWg.png" style='box-sizing: border-box; border: 0px; max-width: 100%; cursor: pointer; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 239px;'/></td></tr></tbody></table>

 

  

  

 * NOTA: Para acceder de nuevo a la pantalla de configuración, pulsa doble click sobre el nodo central o nodo tienda.

 *

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 8.9235%;"><img class="fr-fil fr-dib" data-attachment="[object Object]" data-id="2043069132958" src="../../../../docs_assets/images/88tKaui_gV1L6knip9hhuVV48snHX8juDg.png" style="width: 34px;"/></td><td style="width: 91.0765%; vertical-align: top;"><p style="margin-left: 0cm; text-align: left; line-height: 115%; font-size: 15px; font-family: Calibri, sans-serif; margin-bottom: 10pt;"><span style="font-family: Tahoma,Geneva,sans-serif;"><span style="font-size: 13px;">El siguiente paso es crear tantas tiendas como sean necesarias siguiendo un proceso análogo a la creación de Central, pero desde el menú contextual (botón derecho) del nodo central. De esta manera no sólo creamos el nodo de la tienda, sino que lo relacionamos directamente con el nodo Central, quedando ambas API’s intercomunicadas de forma bidireccional.</span></span></p><p style="margin-left: 0cm; text-align: left; line-height: 115%; font-size: 15px; font-family: Calibri, sans-serif; margin-bottom: 10pt;"><br/></p><p><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(235, 107, 86);">IMPORTANTE (sólo para versiones anteriores a la 4.4.2200.26):</span></strong> </span></p><p><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(44, 130, 201);">Para cada tienda tendremos una base de datos vacía,</span></strong> y será necesario ejecutar (sólo en versiones anteriores a la <strong>4.4.2200.26</strong>) el procedimiento almacenado <strong>PAhora_Planes_VuelcaABBDD</strong> de la siguiente manera:</span></p><p style="margin-left: 20px;"><span style="font-family: Terminal, monospace; color: rgb(44, 130, 201);">EXEC PAhora_Planes_VuelcaABBDD 0,0</span></p></td></tr></tbody></table>

 

![](../../../docs_assets/images/T2tkFzc1-3Uivv2XQcjzI0tDPDJwNtuMcg.png)

  

Entre los nodos (tienda y central) aparece una línea que indica si hay conexión (1) o no hay conexión (2).

![](../../../docs_assets/images/ElDgDqIKM0KwaKjVJKUcSoxPvyJ1dJKryg.png) ![](../../../docs_assets/images/apDLzGGyYtbt9OKRwv1PFC1LaHwWv7jvIg.png)

La propia creación de los nodos supone la activación automática de los mismos, sin embargo, existe la opción de activar y desactivar dichos nodos desde el menú contextual, con el fin de gestionar la sincronización del nodo con la central. Puede desactivarse para no crear mensajes y, por tanto, ni enviar ni recibir mensajes.

RECUERDA:  _La base de datos de cada tienda debe estar completamente vacía antes de iniciar el proceso de creación de tiendas y sincronización._

Al pulsar sobre crear tienda, sale una ventana análoga a la anterior. Se rellena como se muestra en el ejemplo.

![](../../../docs_assets/images/-CtOWkVNI1-FLNjEXHC1G145XzZ1irP_wQ.png)

Si todo ha ido correctamente saldrá un nuevo nodo con la tienda conectado directamente al nodo central. Y una notificación indicará que ha sido creado correctamente.

![](../../../docs_assets/images/QzPEnYwecodww4vcbZVjIv4fsgAE4J_CYw.png)

  

En este ejemplo creamos una segunda tienda.

Al rellenar el formulario si ya tenemos todas las delegaciones asignadas a tiendas, en el desplegable no saldrá ninguna salvo el texto Delegación. En el ejemplo tenemos dos delegaciones ya hemos utilizado una para la primera tienda y queda disponible la segunda.

![](../../../docs_assets/images/QNgqzifcTzgl3OldLyeuzn_DT-yRA_kT8g.png)

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 6.8322%;"><img class="fr-fil fr-dib" data-attachment="[object Object]" data-id="2043069144815" src="../../../../docs_assets/images/wPDJ4nnm4gqlveFfy0mtllRpUEazicfsNA.png" style="width: 34px;"/></td><td style="width: 93.0411%;"><span style="color: rgb(0, 0, 0); font-family: Tahoma, Geneva, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;">El siguiente paso, tras la creación de los nodos, es la activación de los catálogos.</span></td></tr></tbody></table>

 

Se entiende por catálogo el conjunto de mensajes asociados a un tipo de nodo específico. En el caso de la TPV Offline disponemos de dos catálogos diferentes: TPV Central y TPV Tienda. Ambos catálogos tienen mensajes de entrada y salida bien diferenciados, de forma que el nodo central activará, por ejemplo, mensajes de alta, modificación y borrado de artículos, generando de forma automática un mensaje de sincronización con destino a la tienda cada vez que se modifique un artículo. Con la misma filosofía se gestionan y procesan todos los objetos y colecciones (maestros) que requiere la TPV para su correcto funcionamiento.

De igual forma, las aperturas y cierres de caja, los tickets y los movimientos de entrada y salida de caja, tienen asociados mensajes en el catálogo TPV Tienda para su envío a Central. 

Todo este juego de mensajes se gestiona de forma transparente al usuario, siendo necesario únicamente la activación del mismo desde el módulo de comunicación. 

  

 * IMPORTANTE: En cualquier momento se puede desactivar el catálogo, sin embargo, no es recomendable hay que tener en cuenta que la desactivación supone que no se volverán a crear mensajes en el nodo sobre el que se desactiva el catálogo y que, por tanto, podría quedar desactualizada la base de datos. Una posterior activación no revisará si ha habido cambios desde la desactivación que necesiten sincronización.

Para activar los catálogos pulsar en el menú contextual la opción Activar Catalogo de Central.

![](../../../docs_assets/images/VlK31G22Bd2WPcc9mCww_pB3h4xCypWnow.png)

  

Repetir el proceso con elCatálogo de tienda.![](../../../docs_assets/images/wy2nOzFyYu3GesZmvYJEbu7OTh0-LtQBHw.png)

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 7.6687%;"><img class="fr-fil fr-dib" data-attachment="[object Object]" data-id="2043069150086" src="../../../../docs_assets/images/tBQFgkxNo8epYgcl_i0-3-iTb51BN9FIfA.png" style="width: 34px;"/></td><td style="width: 92.2045%;"><p style="margin-left: 0cm; text-align: left; line-height: 115%; font-size: 15px; font-family: Calibri, sans-serif; margin-bottom: 10pt;"><span style="font-family: Tahoma,Geneva,sans-serif;"><span style="font-size: 13px;">El último paso del proceso de despliegue inicial es la sincronización de maestros.</span></span></p></td></tr></tbody></table>

 

La sincronización de maestros genera mensajes para todos los registros contenidos en la base de datos central y relacionados con alguno de los mensajes del catálogo activo del nodo. Dependiendo del tamaño de la base de datos puede llegar a generar uno o varios mensajes por cada uno de los objetos. Por ejemplo, en una tabla con 100.000 artículos se enviarán 10 mensajes de 10.000 artículos en cada uno, procesándose cada uno de estos mensajes en la base de datos de la tienda de manera secuencial.

Al sincronizar los maestros, los iconos muestran el número de mensajes que se procesan (envían y reciben).

![](../../../docs_assets/images/hjEvlGUpMEribwpQBMpkfjKddMocbBEQEQ.png)

Existe la opción de sincronizar los maestros desde el nodo Central, lo cual supone enviar todos los mensajes a todas las tiendas configuradas y activas. O sincronizarlos desde el menú contextual del nodo de tienda, de forma que sólo se pasarán los mensajes a esa tienda en concreto.

Puesto que el proceso es síncrono, es decir, se respeta el orden y la secuencia de los mismos (hasta que no se procesa correctamente el mensaje 1 no se procede a procesar el mensaje 2), la sincronización de los maestros puede llegar a demorarse.

Para sincronizar pulsar la opción "Sincronizar Maestros" en el menú contextual.

![](../../../docs_assets/images/iAKOwFVOGBm-J4KVT-_f9HWzoiyMV-TVjw.png)