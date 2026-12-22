# ERP - Proceso de ventas

El circuito de ventas es el proceso necesario para llevar a cabo una venta, desde la generación de la oferta o pedido hasta la emisión de la factura.

  

El proceso general a seguir sería el siguiente:

  

OFERTA - >PEDIDO - > ALBARÁN -> FACTURA

  

No siendo necesario partir de una oferta o presupuesto y pudiendo avanzar el paso de la emisión del albarán, generando la factura o generándola y actualizándola desde el formulario de pedido.

  

  

Requisitos previos

  

Para realizar una venta será necesario tener dados de alta los siguientes objetos:

  * Cliente.
  * Artículo.
  * Generar Stock si es un artículo inventariable (Mediante compra a proveedor o con movimiento manual de almacén).

  

Mediante el menú nuevo daremos de alta todos los objetos que vamos a necesitar.

  

  

Alta cliente

La ficha de cliente se divide en dos secciones, la cabecera superior y la sección inferior organizada mediante pestañas.

  

  

  

![](../../../../docs_assets/images/LKEc_vGifeBi7xJ-4gvoBbGbLYrpb2Gyyw.png)

  

  

 * DATO: Para ampliar información sobre los datos necesarios de cada campo podemos consultar el manual de Ficheros Maestros [en este enlace](http://videos.ahora.es/Manual/1114).

 *

  

Alta de artículo

  

Al igual que en la ficha de cliente, ésta se divide en dos secciones: la cabecera y la sección inferior organizada con pestañas.

  

  

![](../../../../docs_assets/images/yXeMAIFz8nIQzMvaNOQnlMYDVjNkZ3uN6Q.png)

  

  

Al rellenar la ficha y guardar los datos se habilitará la pestaña “Precios”, dónde indicaremos un precio para cada una de las listas de precios que tengamos creadas, tanto de proveedores cómo de clientes.

  

Para acceder a las listas de precios realizaremos una nueva búsqueda de “precios clientes” o “precios proveedor”. En cada lista podemos añadir distintos artículos y definir un precio para cada una de ellas.

  

  

  

![](../../../../docs_assets/images/RsZuRI8gM5B4YY7uQ67nU8lq9LevffGtYg.png)

  

  

Desde este formulario podremos ir añadiendo artículos a la lista y definir los precios. También podremos trabajar con revisiones (Menú procesos -> cerrar versión actual, posteriormente creamos una nueva versión sobre la que haremos modificaciones), en caso de que vayamos actualizando las listas de precio y queramos mantener un histórico.

  

  

  

Movimientos manuales de Stock

  

En este apartado veremos cómo generar stock del artículo en el ERP mediante un movimiento manual de almacén. Esto puede ser útil cuando necesitamos reflejar el stock del almacén en el ERP tras la implantación.

  

 * DATO: Al dar una entrada rápida de stocks en el almacén, deberemos tener en cuenta que este stock no será valorado.

 *

  

En la zona de menús lateral, dentro de Gestión y Almacén encontraremos el proceso “Movimientos Manuales”

  

  

![](../../../../docs_assets/images/P5W3xZf_F1mQ39ERqwd6qm8eHqxrjfCjfg.png)

  

A continuación, se nos abrirá el siguiente formulario:

![](../../../../docs_assets/images/m63e8DMTsodPPi9vYahBFwqcHgUvIWeOkA.png)

  

Seleccionaremos el tipo de movimiento a realizar y la fecha en la que aparecerá reflejado ese movimiento. Una vez seleccionado, se nos habilitará la grid para indicar el artículo sobre el que vamos a efectuar el movimiento:

  

  

![](../../../../docs_assets/images/n_85YzIGZE0hbLSuc8CeYkR76j7zCHo6Lw.png)

  

  

Al seleccionar el artículo, en la columna “Cantidad”, deberemos indicaremos la cantidad de producto que queremos añadir. A continuación se nos habilitará la grid inferior y nos reflejará los niveles y necesidades de stock en el almacén seleccionado:

  

![](../../../../docs_assets/images/REUcwIhqHF8JiV4xikk1Ut2b0o2280AMSw.png)

  

Podremos realizar el mismo tipo de movimiento sobre distintos almacenes y con distintos niveles de stock de manera simultánea.

  

En el caso de los artículos que trabajen con lotes o números de serie, deberemos asignarlos en esta grid

![](../../../../docs_assets/images/rWkirFfuA-cIcGuDqdE4UgFd3KwMhNLoIg.png)

  

Grid inferior del formulario de Movimientos de Almacén: Artículos con número de serie.

  

![](../../../../docs_assets/images/-cAVaxWfSqRb7ZNsuArqJPFCaLZaTJHICg.png)

  

  

  

  

  

Cuando tengamos seleccionado el almacén y la cantidad asignada a ese almacén, pulsaremos aceptar y podremos consultar el nuevo nivel de stock en el Menú -> Gestión -> Almacén -> Stocks

  

  

![](../../../../docs_assets/images/c1pbr4zSK5WpXeN-eTNm9rQTbwxO9ekoLA.png)

  

  

  

Filtraremos para localizar el artículo deseado y podremos consultar su nivel de stock actualizado para cada almacén.

  

  

![](../../../../docs_assets/images/QYR2f8fptd7V9bePpsuF-G2fDcW9XUGucw.png)

  

  

Inicio del proceso de venta

  

Una vez creados todos los objetos necesarios para llevar a cabo el circuito de venta procederemos a iniciarlo mediante una oferta realizada a un cliente, conforme avance el proceso iremos creando el pedido, así como el posterior albarán y la factura.

  

Oferta

  

Como hemos comentado anteriormente la oferta no es un documento requerido para iniciar el proceso de venta, se utiliza a modo de presupuesto y no genera movimientos en el almacén.

  

Alta de nueva oferta

  

Existen distintas formas de crear una oferta:

  * Desde la barra de acciones -> Botón nuevo -> Oferta (Cliente)
  * A través de una búsqueda de la colección -> árbol de objeto -> Menú contextual ->Nuevo.
  * Generar la oferta a partir del formulario de una oferta existente.

  

 * NOTA: En caso de no visualizar alguna de estas opciones, debemos contactar con nuestro administrador del ERP. 

 *
Desde la barra de acciones pulsaremos sobre “Nuevo” y en el objeto “Oferta”.

  

Se nos abrirá la ventana de oferta, en la que rellenaremos la cabecera de la oferta con el campo requerido “Cliente” y otros campos que nos sean útiles, cómo el empleado que elabora la oferta u otros datos que encontraremos en las pestañas de la zona superior derecha: datos económicos cómo la forma de pago, si tiene Recargo de Equivalencia, los descuentos que queramos aplicar a la oferta o la delegación del cliente a la que realizamos la oferta.

  

![](../../../../docs_assets/images/xNRA_az_c_FS6E_2kkxRKu7f30DohraXnw.png)

  

  

Cuando hayamos rellenado los datos del formulario, pulsaremos el botón “Guardar” situado en la esquina inferior izquierda.

  

Esta acción nos habilitará la grid de la mitad inferior en la que añadiremos las líneas de artículo que compondrán la oferta.

  

Podremos añadir artículos filtrando por el Id de Artículo, por la descripción o abriendo el buscador de artículos situándonos en el campo Id de Artículo y pulsando la tecla F2 o F3.

  

![](../../../../docs_assets/images/lPXP3hwMcWI_RwovzYJQ3qYlbbeMFbD75A.png)

  

Este buscador nos permitirá filtrar artículos mediante diferentes criterios y nos los mostrará en la grid superior. Marcaremos en la primera columna los artículos que deseemos añadir y nos los almacenará en la grid inferior. Al pulsar el botón “Aceptar” nos añadirá los artículos a la oferta.

  

  

Podremos modificar la oferta según las necesidades:

  

  * Anular una línea de artículo
  * Anular toda la oferta
  * Formalizar Oferta
  * Crear una revisión / versión de la oferta
  * Generar un pedido a partir de la oferta

  

Anular una línea de artículo

  

Mediante click derecho del ratón sobre la línea del artículo se nos abrirá un menú contextual, si pulsamos anular, ese artículo no se añadirá al pedido, pero no se eliminará de la oferta, quedará en estado anulado.

  

  

![](../../../../docs_assets/images/ygHHZyFczhCLkKNz45est0EX_gSxV5WSig.png)

  

  

  

Anular toda la oferta

  

Para rechazar toda la oferta deberemos indicar un motivo de rechazo (1) en la pestaña de la oferta habilitada para tal efecto, así como la fecha en la que se rechaza la oferta (2).

  

Después en el menú oferta pulsaremos sobre Rechazar / anular líneas (3).

  

  

![](../../../../docs_assets/images/MV3sUVZzvsSj_kZbxHWHYgvIAB-YotT2tA.png)

  

  

De esta manera quedará rechazada toda la oferta y así lo indicará en el estado de la oferta (Fig. 11).

Este paso es reversible accediendo al menú Oferta y pulsando sobre “Cancelar rechazo / anulación de líneas”.

  

![](../../../../docs_assets/images/uiZvQT6n7q3H0aiK1B-o4FxdEvuH9JUUrg.png)

  

Formalizar Oferta

  

Si el cliente acepta la oferta podremos formalizarla desde el siguiente menú. (de generada pasa a estado aceptada).

  

  

![](../../../../docs_assets/images/a3xxIZiTtn3B7wOR6sIQ46MJUP2yllL0Hw.png)

  

  

Crear una revisión

  

Tras una modificación de la oferta podemos generar una nueva versión para enviarla al cliente.

  

  

![](../../../../docs_assets/images/84ku0CcFD0ykS1fNKTf73gsCZYC9VwGP0Q.png)

  

Convertir en pedido

  

Una vez la oferta esté aceptada por el cliente procederemos a convertirla en pedido. Para ello podemos bien convertir toda la oferta a pedido desde el menú oferta; o podemos generar varios pedidos desde una misma oferta, marcando previamente las líneas de oferta que queremos que pasen a pedido, abriendo el menú contextual sobre la línea.

  

Convertir oferta en pedido. 

  

![](../../../../docs_assets/images/aYzxF19uLGkCEQ5CgVNoRIkyIKU_hXAvTQ.png)

Marcar líneas para pedido.

![](../../../../docs_assets/images/XjBjbOcbFbx3RfnmVU29mL52sqZMLwv-0A.png)

Pedido

  

Al convertir una oferta en pedido podremos abrir el formulario de pedido o bien crearlo de cero desde el menú “Nuevo” pulsando sobre “Pedido” y rellenando los datos del formulario igual que al realizar una oferta.

  

  

![](../../../../docs_assets/images/kA2O4Y7ID1fwLbsd0ehqBgVttSVzKWLssQ.png)

  

Generar un pedido supone realizar una reserva de stock en el almacén. Es posible realizar modificaciones de artículos y cantidades en el pedido.

  

Desde un pedido podremos generar un albarán o directamente una factura según nuestro propio proceso.

  

Generar Albarán

  

Podremos generar el albarán a partir del pedido, esto se realizará desde el menú Albarán pulsando sobre “Generar” o sobre “Generar y actualizar”, si deseamos marcar la salida del producto de nuestro almacén.

  

A continuación, se nos abrirá un formulario de confirmación de los datos del albarán.

  

<table class="fr-no-borders" style="box-sizing: border-box; max-width: 100%;  border-collapse: collapse; border-spacing: 0px; cursor: default; border: none; color: rgb(24, 50, 71); font-family: Tahoma, Helvetica, Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 656.875px;"><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; cursor: text; font-size: 13px; padding: 4px; border: 1px none rgb(175, 175, 175); width: 328.438px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><div class="image-container d-inline-block" style="box-sizing: border-box; display: inline-block; font-size: 13px; line-height: 18px; margin: 0px; word-break: normal; overflow-wrap: break-word;"><a class="image-enlarge-link" href="https://s3.amazonaws.com/cdn.freshdesk.com/data/helpdesk/attachments/production/2043027680850/original/f4clFn-dh0lUYqqdmqoc2VWKYrcgqcXSSQ.png?1560454826" style="box-sizing: border-box; color: rgb(41, 171, 226); text-decoration: none; font-weight: bold;" target="_blank"><img class="fr-fic fr-dii lightbox-image" data-attachment="[object Object]" data-id="2043290893161" data-uniquekey="1560454267018" src="../../../../docs_assets/images/ZpB7qnkPcLtxK_xqM9GcXNhxxSZ3hcczIA.png" style="box-sizing: border-box; max-width: calc(100% - 10px); vertical-align: bottom; border: 0px; display: inline-block; float: none; margin-left: 5px; margin-right: 5px; width: 310px; height: 157.906px;"/></a></div></span></td><td style="box-sizing: border-box; cursor: text; font-size: 13px; padding: 4px; border: 1px none rgb(175, 175, 175); width: 328.438px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><br style="box-sizing: border-box;"/><img class="fr-fic fr-dii lightbox-image" data-attachment="[object Object]" data-id="2043290893188" data-uniquekey="1560454267018" src="../../../../docs_assets/images/AWS0ba4uz6egB-EohdCeDOEndoNjDtgqzw.png" style="box-sizing: border-box; max-width: calc(100% - 10px); vertical-align: bottom; border: 0px; display: inline-block; float: none; margin-left: 5px; margin-right: 5px; width: 297px;"/></span></td></tr></tbody></table>

 

  

  

  

  

<table class="fr-no-borders" style="box-sizing: border-box; max-width: 100%;  border-collapse: collapse; border-spacing: 0px; cursor: default; border: none; color: rgb(24, 50, 71); font-family: Tahoma, Helvetica, Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 656.875px;"><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; cursor: text; font-size: 13px; padding: 4px; border: 1px none rgb(175, 175, 175); width: 328.438px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Generando un albarán.<br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><img class="fr-fic fr-dib lightbox-image" data-attachment="[object Object]" data-fileid="2043027681025" data-id="2043290893174" data-index="23" src="../../../../docs_assets/images/G74w_vf6V-H3Ja8aOcOFAMm5_uSCJZu07g.png" style="box-sizing: border-box; max-width: 100%; vertical-align: top; border: 0px; margin: 5px auto; display: block; float: none; width: 320px;"/></span></td><td style="box-sizing: border-box; cursor: text; font-size: 13px; padding: 4px; border: 1px none rgb(175, 175, 175); width: 328.438px;"><p style="box-sizing: border-box; margin: 0px; font-size: 13px; line-height: 18px; word-break: normal; overflow-wrap: break-word; padding-top: 4px; color: rgb(24, 50, 71);"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Formulario de confirmación de albarán</span></p><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib lightbox-image" data-attachment="[object Object]" data-fileid="2043027681097" data-id="2043290893185" data-index="24" src="../../../../docs_assets/images/mFxMF_MPQBBXObSiPwwvRmDd1Hg_6DxUsg.png" style="box-sizing: border-box; max-width: 100%; vertical-align: top; border: 0px; margin: 5px auto; display: block; float: none; width: 297px;"/></span></td></tr></tbody></table>

 

  

  

Generar Factura

  

Podremos generar directamente la factura a partir del pedido, esto se realizará desde el menú Factura pulsando sobre “Generar” o sobre “Generar y actualizar” si deseamos contabilizar la factura al momento de generarla.

Igual que en el paso anterior se nos abrirá un formulario para confirmar los datos del albarán y posteriormente se abrirá un segundo para confirmar los datos de la factura.

  

<table class="fr-no-borders" style="box-sizing: border-box; max-width: 100%;  border-collapse: collapse; border-spacing: 0px; cursor: default; border: none; color: rgb(24, 50, 71); font-family: Tahoma, Helvetica, Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 656.875px;"><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; cursor: text; font-size: 13px; padding: 4px; border: 1px none rgb(175, 175, 175); width: 328.438px;"><p align="left" style="box-sizing: border-box; margin: 0px; font-size: 13px; line-height: 18px; word-break: normal; overflow-wrap: break-word; padding-top: 4px; color: rgb(24, 50, 71);"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Generando una factura</span></p><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib lightbox-image" data-attachment="[object Object]" data-fileid="2043027681307" data-id="2043290893176" data-index="25" src="../../../../docs_assets/images/xYN8wIH_hC8yJx3gZGg0QH1KpzXjJ9BCJQ.png" style="box-sizing: border-box; max-width: 100%; vertical-align: top; border: 0px; margin: 5px auto; display: block; float: none; width: 318px;"/></span></td><td style="box-sizing: border-box; cursor: text; font-size: 13px; padding: 4px; border: 1px none rgb(175, 175, 175); width: 328.438px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Formulario confirmación factura<br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><br style="box-sizing: border-box;"/><img class="fr-fic fr-dib lightbox-image" data-attachment="[object Object]" data-fileid="2043027681324" data-id="2043290893183" data-index="26" src="../../../../docs_assets/images/iJJpJHsM87_rxxl26LSjrNBBfWKA2nGU3g.png" style="box-sizing: border-box; max-width: 100%; vertical-align: top; border: 0px; margin: 5px auto; display: block; float: none; width: 296px;"/></span></td></tr></tbody></table>

 

  

  

  

  

  

Marcar para albaranear o facturar

  

Si tenemos un cliente con varios pedidos podemos marcar el pedido para albaranear o para facturar desde el menú “Pedido”.

  

  

![](../../../../docs_assets/images/Hkd1JtuUeSJpzcEeqff5b2DPK5obEJ0Ntw.png)

  

  

Al realizar esta acción podremos agrupar en un mismo albarán o factura el contenido de varios pedidos.

  

También podemos marcar para albaranear o facturar las líneas de artículo o una parte de la línea (cierta cantidad), de forma que podamos albaranear o facturar únicamente una parte de un pedido o de varios.

  

  

Para realizar esto desplegaremos el menú contextual pulsando con el click derecho sobre la línea del artículo, a continuación, se nos preguntará por la cantidad que deseamos marcar.

  

  

![](../../../../docs_assets/images/7gNsNN5XrUzwr7RlM4-f-uiTKplR6ej60A.png)

  

  

Del mismo modo procederemos a marcar para facturar.

  

  

Punteo de pedidos y albaranes

  

Una vez hemos marcado para albaranear o facturar ciertos pedidos o albaranes, o ciertas líneas de un pedido o albarán, podremos unificar todo ello en un mismo albarán o factura mediante el punteo.

  

Para acceder a la herramienta de punteo acudiremos al menú principal -> Gestión -> Punteo

En esta carpeta encontraremos distintas opciones en función de si el punteo es para un proveedor o para un cliente, o para un pedido o un albarán.

  

Cuando abramos una de estas opciones se nos presentará una ventana (Fig. 22) en la que deberemos seleccionar el cliente o proveedor sobre el que hayamos hecho el punteo (1)

  

![](../../../../docs_assets/images/2rXKZXDTzm7dZr3YbXjNWxByfzq-uCR_1Q.png)

  

  

  

Inmediatamente nos aparecerán en la grid superior (1) los Pedidos o Albaranes marcados o que tienen líneas de artículo marcadas y, al seleccionar una línea de la grid, nos aparecerán los artículos asociados a ese documento en la grid inferior (3). En esta grid marcaremos los artículos que queramos agrupar en un mismo albarán o factura.

Para generar el albarán o la factura deberemos acudir al menú superior (Fig. 23) y seleccionar la opción de generar o generar y actualizar. Se nos abrirá un formulario para confirmar los datos del albarán o factura y al aceptarlo quedará generado el documento.

  

  

![](../../../../docs_assets/images/eezl1WouyF-jeMIFedvq62vRnTA6nUx0LA.png)

  

  

Plantillas de oferta y pedido

  

Si de forma habitual se realizan ofertas o pedidos, tanto de cliente como de proveedor, que contienen siempre el mismo grupo de artículos podemos guardar una plantilla desde el menú “Oferta” o “Pedido”, pulsando sobre crear plantilla. Se nos abrirá el formulario de plantilla.

  

  

![](../../../../docs_assets/images/CMDUcAN1fJu9PJwisrR_xiG26ZkPHqoyBg.png)

  

Completaremos el formulario dando un nombre a la plantilla (1) y seleccionando si se trata de una oferta o pedido de cliente o a proveedor. Por último, añadiremos las líneas de producto y las cantidades que queramos predefinir.

Para recuperar una plantilla deberemos pulsar sobre el menú “Oferta” o “Pedido”, según lo que estemos generando, y después clicaremos sobre insertar plantilla.

  

  

Albarán

  

Desde el formulario del albarán, podremos modificar o añadir artículos, actualizar el albarán desde su menú para generar la salida de mercancía del almacén y marcar líneas de artículo para facturar o generar la factura del albarán completo desde el menú “Factura” pulsando sobre generar y marcando que sí que deseamos marcar todo el albarán para facturar en la ventana de alerta que se abrirá.

  

  

![](../../../../docs_assets/images/L0FvrOlXhrURrIQPtBChH61SBdg8uBsXgw.png)

  

  

Al confirmar los datos de la factura en el formulario, podremos visualizarla pulsando el botón “Facturas” situado bajo el menú principal en la esquina superior izquierda.

  

  

Factura

Desde el formulario de factura ya no podremos modificar ni añadir artículos. Para ello deberemos realizar una nueva factura, marcarla como rectificativa y desde el menú “Factura” asignar la factura que se va a rectificar.

  

  

![](../../../../docs_assets/images/BA4gJJiEMdsm7pz7Z2djhAv-Xyrs5ecpLA.png)

  

  

Para generar el apunte contable de la factura, deberemos actualizarla desde el menú “Factura”.

  

A continuación, veremos cómo crear una fianza o anticipo y asociarlo a una factura o a varias si el anticipo es superior al importe de la primera factura.

  

  

  

  

Anticipos

Para crear un anticipo podremos hacerlo desde el formulario de pedido o desde el formulario de factura. Desde el menú “Pedido” o “Factura”, según sea el caso, pulsando sobre crear anticipo.

Al abrirse el formulario de anticipo deberemos rellenar una serie de campos detallados a continuación:

  

<table border="0" cellpadding="0" cellspacing="0" class="fr-no-borders" style="box-sizing: border-box; max-width: 100%;  border-collapse: collapse; border-spacing: 0px; cursor: default; border: none; color: rgb(24, 50, 71); font-family: Tahoma, Helvetica, Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial;"><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; cursor: text; font-size: 13px; padding: 4px; border: 1px none rgb(175, 175, 175);" width="326"><p align="center" style="box-sizing: border-box; margin: 0px; font-size: 13px; line-height: 18px; word-break: normal; overflow-wrap: break-word; padding-top: 4px; color: rgb(24, 50, 71);"></p><div class="image-container" style="box-sizing: border-box; font-size: 13px; line-height: 18px; margin: 0px; word-break: normal; overflow-wrap: break-word;"><a class="image-enlarge-link" href="https://s3.amazonaws.com/cdn.freshdesk.com/data/helpdesk/attachments/production/2043027681605/original/ClZGxnCXBwUXrJINvAz095wpRZ2YVvFfAQ.png?1560455152" style="box-sizing: border-box; color: rgb(41, 171, 226); text-decoration: none; font-weight: bold;" target="_blank"><img class="fr-fic fr-dib lightbox-image" data-attachment="[object Object]" data-fileid="2043027681605" data-id="2043290893191" data-index="34" src="../../../../docs_assets/images/v7I56zwNJg9J1I8omaZ_J3MoZjN8ctElEw.png" style="box-sizing: border-box; max-width: 100%; vertical-align: top; border: 0px; margin: 5px auto; display: block; float: none; width: 318px; height: 396.645px;"/></a></div><p></p></td><td style="box-sizing: border-box; cursor: text; font-size: 13px; padding: 4px; border: 1px none rgb(175, 175, 175);" width="326"><p align="center" style="box-sizing: border-box; margin: 0px; font-size: 13px; line-height: 18px; word-break: normal; overflow-wrap: break-word; padding-top: 4px; color: rgb(24, 50, 71);"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><br style="box-sizing: border-box;"/></span></p><p style="box-sizing: border-box; margin: 0px; font-size: 13px; line-height: 18px; word-break: normal; overflow-wrap: break-word; padding-top: 4px; color: rgb(24, 50, 71);"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><br style="box-sizing: border-box;"/></span></p><ul style="box-sizing: border-box; padding: 0px 0px 0px 40px; margin: 8px 0px 4px; list-style: outside disc; line-height: 17px;"><li style="box-sizing: border-box; line-height: 18px; font-size: 13px; margin: 0px; word-break: normal; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Descripción o nombre del anticipo</span></li><li style="box-sizing: border-box; line-height: 18px; font-size: 13px; margin: 0px; word-break: normal; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Establecer la forma de pago del anticipo</span></li><li style="box-sizing: border-box; line-height: 18px; font-size: 13px; margin: 0px; word-break: normal; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Cliente que realiza el anticipo</span></li><li style="box-sizing: border-box; line-height: 18px; font-size: 13px; margin: 0px; word-break: normal; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Pedido al que se asocia el anticipo</span></li><li style="box-sizing: border-box; line-height: 18px; font-size: 13px; margin: 0px; word-break: normal; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Factura a la que se asocia el anticipo</span></li><li style="box-sizing: border-box; line-height: 18px; font-size: 13px; margin: 0px; word-break: normal; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Marcamos si deseamos crear una factura del anticipo</span></li><li style="box-sizing: border-box; line-height: 18px; font-size: 13px; margin: 0px; word-break: normal; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Tipo de IVA</span></li><li style="box-sizing: border-box; line-height: 18px; font-size: 13px; margin: 0px; word-break: normal; overflow-wrap: break-word;"><span dir="ltr" style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Tipo de operación asociada al anticipo</span></li></ul></td></tr></tbody></table>