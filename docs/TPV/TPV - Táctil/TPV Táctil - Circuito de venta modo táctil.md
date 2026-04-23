# TPV Táctil - Circuito de venta modo táctil

El circuito de venta en AHORA TPV con Skin táctil, no varía en funcionalidad con respecto a la versión clásica, pero sí en apariencia y en alguna acción que se explica en este artículo. 

  

En este vídeo puedes ver de forma rápida como es un circuito de venta completo con el modo táctil de AHORA TPV.

  

<div class="video-wrapper"><iframe src="https://www.youtube.com/embed/3BRyGPAECLg?&amp;wmode=opaque" title="YouTube video player" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>

  

  

Facilita al usuario el poder utilizar los procesos habituales mediante una [botonera de accesos directos en la parte inferior del ticket](TPV%20Táctil%20-%20Entorno.md).

  

  

![](../../docs_assets/images/jZKpLE8VU96NeT7GR6lOkYgvNQMKrt74kg.png)

  

El proceso de venta se inicia con la [apertura de la caja](../TPV%20-%20Funcionalidad/TPV%20-%20MENÚ%20CAJA%20-%20Operativa%20de%20Caja.md), inicialmente si la caja está cerrada, no tendremos la botonera visible. Desplegaremos el Menú de la aplicación -> Sección CAJA y procederemos a realizar la [apertura de caja como en el Skin clásico](../TPV%20-%20Funcionalidad/TPV%20-%20CAJA%20-%20Apertura.md).

  

  

Una vez abierta la caja, si hemos parametrizado que se inicie con un nuevo ticket después de la apertura de la misma, tendremos ya la botonera visible, en caso contrario, pulsaremos el icono de opción de nuevo ticket de la parte superior de la aplicación.

  

![](../../docs_assets/images/Nvqqcr6OyMf2a--oZ6jV6ZW1Nncq_7RjBg.png)

  

  

Cuando ya tenemos un nuevo ticket abierto, el siguiente paso es proceder a insertar líneas con artículos, podemos realizarlo desde:

  * El buscador de familias (1).
  * Buscador de código de barras (2)
  * El Buscador/ inserción rápida (3)

  

![](../../docs_assets/images/Faz5dcqWFUw-KpCA8lC09vxad_8scopqYA.png)  

Si hemos parametrizado que el foco del tabulador se posicione sobre el campo "Línea de artículo", "Código de barras" , directamente, al iniciar un ticket el foco de inserción aparecerá en el campo escogido, no obstante, siempre podremos modificar el parámetro o el foco haciendo click con el ratón.

  

Al igual que se comenta en el [artículo anterior,](TPV%20Táctil%20-%20Familias%20asociadas%20y%20Artículos%20favoritos.md) desde la opción de artículos "Favoritos" podremos acceder a los artículos más vendidos, los que se encuentran en en promoción, o los que se hayan seleccionado. para que aparezcan en esa sección de "Favoritos".

  

Para utilizar la búsqueda por familias, se debe seleccionar la familia y automáticamente se despliegan los artículos que estén asociados a ella.

  

![](../../docs_assets/images/41EDDzH42zrnhEq_VPLvXw4XuZPvV5eZVA.png)

  

  

Una vez elegido el artículo, podemos modificar; la cantidad, el precio y los descuentos. Si tenemos el parámetro que permite realizar esta modificación en estado "Desactivado" no será posible realizar modificaciones.

  

![](../../docs_assets/images/SJyzo5S-HupCwjQ8TYSDikXLBX6mb_xLcg.png)

  

 * DATO: Por defecto, este parámetro en la base de datos vacía, está desactivado y en la Base de datos con datos de "Demo" se encuentra activado. Para ampliar información sobre este parámetro, puede consultar la documentación técnica como usuario registrado.

 *

  

La inserción del artículo mediante los campo Código de Barras y Artículo, puede variar en función de tener activado el parámetro de "Inserción directa" o desactivado. Igual que sucede en el Skin clásico, si el parámetro se encuentra activo, y no es necesario seleccionar ninguna propiedad o lote del artículo, el artículo se inserta directamente en la línea del ticket.

![](../../docs_assets/images/KrgIBcQ5NJXuxIy4ltR_Wi6hL5mWogW5-g.png)

  

  

Al introducir un código de barras de un artículo con propiedades, es necesario seleccionar la propiedad o propiedades del mismo en la gestión de líneas

![](../../docs_assets/images/cY5IWFjPGIKGwCrZSeElr1sBSr-Ea8E8_g.png)

Si en el Código de barras, insertamos un código EAN, este código lleva implícita la talla, el color o ambos (según esté configurado en la ficha del artículo desde AHORA ERP). En el siguiente ejemplo en el código EAN (1) tenemos definido el "Nº 3", lo insertamos en el campo código de barras(2) de forma manual o leemos de la etiqueta con un lector tipo escáner y este se añade de forma automática en la línea del ticket.

  

![](../../docs_assets/images/126baBO5vnYmaxd0e8BcOq9yoYWC9Qc6BQ.png)

  

  

Una vez añadidas todas las líneas del ticket, el siguiente paso será verificar o realizar modificaciones mediante las acciones adicionales que se explican a continuación.

  

Es posible realizar unas acciones adicionales antes de realizar el cobro como puede ser:

  * Editar la cabecera
  * Editar las líneas
  * Modificar el cliente. En caso de que el cliente esté dado de alta en nuestro sistema podremos emitirle una factura completa en lugar de factura simplificada.
  * Eliminar línea
  * Anular línea (Si el parámetro se encuentra activado)

Si el cliente o contacto, no está dado de alta, podemos utilizar la funcionalidad de "Alta de nuevo cliente" o "Alta de contacto". Desde el menú de la aplicación -> sección CAJA -> Clientes, tenemos acceso a los procesos de cliente y podremos dar de alta un nuevo cliente o contacto.

  

 * DATO: Para ampliar información acerca de cómo dar de alta un nuevo cliente o un nuevo contacto [puede consultar siguiente artículo. ](../TPV%20-%20Funcionalidad/TPV%20-%20CAJA%20-%20Clientes.md)

 *

Si hemos modificado y revisado el ticket y todo es correcto, se pasa a realizar el cobro. 

  

Para ello, podemos pulsar el botón Factura simpificada de la botonera de accesos directos de la zona de tickets (1) o el botón cobrar con forma de impresora de la parte superior de AHORA TPV(2).

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 45.7898%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043275208654" src="../../../docs_assets/images/dkLUUm0nIKcVxO2iAVZ9p2b740e_z99fVA.png" style="width: 321px;"/><br/></td><td style="width: 54.1406%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043275208328" src="../../../docs_assets/images/F1ksV8kfUBv5Eb9vcLjJ2gw3j__6dGJUlg.png" style="width: auto;"/></td></tr></tbody></table>

 

  

En el momento del cobro, si se ha realizado en la cabecera un cambio de cliente y el cliente añadido se trata de crédito y no cliente genérico, se nos habilita una segunda impresora para poder realizar el cobro e impresión de su factura completa, aunque siempre será posible emitir una factura simplificada.

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 50.0000%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043275209439" src="../../../docs_assets/images/CvqZiSwrvMfpe97GIT7a7qL9vbW4lzmowQ.png" style='box-sizing: border-box; border: 0px; vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: auto;'/></td><td style="width: 50.0000%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043275209770" src="../../../docs_assets/images/4gNTnATBnH44Mx9W4qbBwMrYCW8GvreyDQ.png" style="width: 349px;"/></td></tr></tbody></table>

 

 * IMPORTANTE: Recordar que en caso de que no nos imprima la factura de clientes era necesario revisar el parámetro del 'Path de listados' de la gestión documental, podemos consultar información acerca de cómo establecer el path en la sección de documentación técnica si somos usuario registrados.

 * Configurador de documentos

En la versión táctil, actualmente el configurador de documentosse utiliza únicamente con los informes HTML estándar. En siguientes HOTFIX, estará disponible la opción de poder personalizar nuestros propios documentos como en la versión de AHORA TPV Skin clásico.