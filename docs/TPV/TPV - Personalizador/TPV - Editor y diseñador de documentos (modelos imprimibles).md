# TPV - Editor y diseñador de documentos (modelos imprimibles)

Introducción

  

Desde la versión 4.4.2400.24 se integra una nueva solución para diseñar documentos en formato ticket. Esta nueva herramienta es el "Diseñador de documentos" y se encuentra dentro del personalizador de AHORA TPV. 

  

![](../../docs_assets/images/3jzd7DFUnJ5Tlge1bSOoyLIHtw9JGwYsHA.png)

Con el diseñador también se incorporan nuevos conceptos y funcionalidades importantes para desarrollar modelos (no solo documentos) como son los [Orígenes de datos](TPV%20-%20Orígenes%20de%20datos.md) y las[Condiciones](TPV%20-%20Condiciones.md).

##  Acceso al diseñador

  

Si quieres acceder al diseñador, es necesario disponer de un usuario con permisos de administración y activar el personalizador.

![](../../docs_assets/images/fLIFV2LP0_BUd7BURu56_fK8iQfnzoe0gg.png)

  

Una vez activado, desde el menú del personalizador (1) accedemos a la sección modelos -> documentos (2).  
![](../../docs_assets/images/IChGzLCmb3fwTqxLEA8D8hGs_0pPMKsphQ.png)

 * IMPORTANTE: El documento originado con el diseñador se va gestionar como cualquier otro modelo. La única diferencia entre un modelo y un documento es que este último va a ser imprimible.

 *

## Estructura del diseñador

  

En la sección documentos encontramos la estructura habitual del personalizador. En la zona central de la pantalla (1) se visualiza el área de diseño y en la parte lateral derecha zona de edición (2), donde se encuentran las distintas secciones del editor como son: Datos del modelo, esquema del modelo, componentes, diseño y parametría.

  

![](../../docs_assets/images/gKhMvBqgV7UEIBARr00KFp367IUMAtcp7Q.png)

  

  

A continuación se explican las distintas secciones en forma de desplegable que se encargarán del proceso de edición de los elementos.

  
![](../../docs_assets/images/fLgpupQdqwZHt1S3GYtaAQ2RVOxgc24QJw.png)

  

(1) Desplegable de selección de modelo : permite elegir el modelo o documento que se quiere editar. Se mostrarán tanto los modelos/documentos estándar con el símbolo de la rueda dentada o engranaje, como los personalizados con un icono de lápiz. En verde se destaca el modelo que actualmente está activo y en uso en la TPV.

  

Si desplegamos los modelos disponibles, actualmente podemos encontrar la factura simplificada dentro de los modelos estándar, esta puede ser utilizada como modelo base para personalizarla al igual que muchos modelos de la aplicación.![](../../docs_assets/images/epCI2NJb_T_6x_sJ0LbH57fzBbSg4GHpeg.png)

  
NOTA: El resto de modelos de documentos se irán integrando mediante entregas semanales según nuestra política de liberación de versiones.

(2) Datos del modelo : Encontramos toda la información referente al modelo.

  * _Id:_ identificador del modelo, este podrá ser utilizado en el objeto de los listados de la caja para ser impreso.
  * _Activado / Desactivado_ : indica si el modelo está o no activo.
  * _Tipo/Área_ : indica el área donde se clasifica el modelo. 

<table class="fr-no-borders" style="width: 64%; margin-right: calc(36%);"><tbody><tr><td dir="ltr" style="width: 49.4259%; vertical-align: top;"><br/><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290399331" src="../../../docs_assets/images/QZ0z5UQ7YX-cdpS4kCVthAqYk_167A4_ow.png" style='box-sizing: border-box; border: 0px; vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 170px;'/></td><td style="width: 50.3437%; vertical-align: top;"><div style="text-align: center;"><br/><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290399479" src="../../../docs_assets/images/P8IMDVkzbH9oMF3cNwSieCiufVSc3FonTw.png" style="width: 165px;"/></div></td></tr></tbody></table>

 
  * _Descripción_ : la descripción del modelo. Será el nombre que se vea en la lista desplegable de modelos, tanto para seleccionar el modelo a la hora de editarlo, como para seleccionarlo para ser mostrado por un subproceso.
  * _Descripción extendida_ : descripción larga del modelo. Únicamente visible en esta ventana.
  * _Origen de datos_ : indica la tabla o vista donde obtendrá la información el modelo. Para conocer mas acerca del Origen de datos [consulta este artículo "TPV - Orígenes de datos](TPV%20-%20Orígenes%20de%20datos.md)".
  * _Filtro_ : indica el filtro que se usa sobre el origen de datos.![](../../docs_assets/images/prNa_uuH9ayiazqBo7zJ4Gxo51x8G0Q5Rw.png)

(3) Esquema del modelo: Encontramos una representación en forma de árbol de la estructura del modelo.

En la captura de abajo podemos ver que el modelo está compuesto de un frame principal que contiene unas secciones, subsecciones y una serie de labels e inputs de texto. Si pulsamos sobre un elemento se resaltará en la pantalla de visualización izquierda. También podemos pulsar en el icono de la papelera para eliminar el elemento.

  

![](../../docs_assets/images/W-I-xe-Cb10P3c6qafqGqUB5OaprW-UzOw.png)

  

(4) Componentes del modelo: En este desplegable encontramos una serie de componentes que podremos añadir. Hay que tener en cuenta que las opciones que aparecerán habilitadas se basan en el elemento que tengamos seleccionado de la ventana de visualización izquierda. Esto es, si hemos seleccionado una sección como en la captura de abajo no podremos añadir un frame ya que no es posible añadir componentes "padre" en los componentes "hijos". Tampoco sería posible añadir ningún componente si, por ejemplo, tenemos seleccionado un componente de último nivel, esto es: inputs, labels, selector de fechas etc. 

  

![](../../docs_assets/images/3xGK05uyculXINNg2h0HtWGhCSSqMN7Tog.png)  

  * Frame ticket: únicamente puede haber un frame en cada modelo.
    * _Frame flotante_ : añade un marco modal  que actuará de contenedor principal del modelo. 
    *  _Frame_ : añade un marco incrustado  que actuará de contenedor principal del modelo. 
  * Sección: un modelo debe tener, al menos, una sección.
    * _Sección_ : una sección es un espacio dentro de un frame que contiene componentes dentro de él. Es necesaria para poder añadir componentes. Una sección puede contener, a su vez, otras secciones dentro.
  * Componente: los componentes deben estar dentro de una sección. Una misma sección puede contener varios componentes y componentes web.
    * _Input_ : campo de texto.
    * _Ahora menú_ : menú estándar o personalizado.
    * _Título_ : añade un título.
    * _Label_ : añade una etiqueta.
    * _Párrafo_ : añade un cuadro de texto.
    * _Selector de caja_ : añade un componente de checkbox.
    * _Grid_ : añade un componente de tipo tabla, igual a los utilizados en los buscadores de la TPV para visualizar la información.
    * _Tabla_ : añade una tabla.
    * _Desplegable con filtro_ : añade un desplegable de selección de objetos donde puede asignarse un origen de datos y un filtro. Este filtro debe ser con formato SQL, por ejemplo _IdFamila ='0'_.
    * _Iframe_ : añade un marco donde pueden ser incrustadas otras páginas html externas a la TPV
  * Componente web:los componentes web deben estar dentro de una sección. Una misma sección puede contener varioscomponentes y componentes web .
    *  _Barra de herramientas_ : añade la barra de herramientas de ahora tpv, es decir, la cabecera de la TPV que contiene el logo, la fecha y hora, el botón Salir etc.
    * _Lista Tickets_ : añade el componente de lista de tickets de ahora tpv
    *  _Buscador simple_ : añade el componente de búsqueda de artículos.
    * _Desglose ticket_ : añade la pantalla del desglose de ticket.
    * _Buscador de familias_ : añade el componente de búsqueda por familias.
    * _Inserción línea de ticket_ : añade el componente de introducción de línea del ticket.

(4) Diseño: aquí se puede dar formato a cada uno de los componentes añadidos. Está dividido en dos secciones: distribución y tamaño y fuente

  * Distribución: las opciones variarán según el elemento seleccionado. El frame y la sección o secciones del modelo tendrán unas opciones y los componentes otras.
    * _Visualización_ : flexible, en bloque o ninguna. Si se selecciona bloque o ninguna, únicamente se mostrará la opción Desbordamiento.
    * _Dirección_ : horizontal o vertical. Indica si los componentes se van a añadir uno al lado de otro o debajo. 
    *  _Cobertura_ : en línea o multilínea. Indica si los componentes se pueden mostrar en más de una línea. 
    *  _Justificado_ : hace referencia a la alineación horizontal.
    * _Alineación_ : hace referencia a la alineación vertical. 
    *  _Desbordamiento_ : determina qué pasa cuando un componente no cabe en el espacio destinado.
  * Tamaño y fuente: en algunas propiedades hay que indicar la unidad de medida: píxeles, % (sobre el tamaño de su contenedor), em, vports y cm. 
    * _Ancho y Alto_ : tamaño del componente. 
    *  _Min Ancho y Min Alto_ :  aunque no necesite tanto tamaño, siempre tendrá, al menos, el indicado aquí.
    * _Max Ancho y Max Alto_ : no sobrepasará estos valores, aunque sea necesario.
    * _Fuente e Índice Z_ :  tamaño de la fuente y el orden cuando de superpone con otro componente.
    * _Alineación de texto:_ izquierda, centrado, derecha y justificado.
    * _Formato de fuente_ : negrita, cursiva, subrayado y tachado.
    * _Fuente y Fondo_ : hace referencia a los colores. Se pueden seleccionar de una caja de colores o indicar el valor en hexadecimal, RGBA o HSLA.
    * _Margen_ : indica el margen del componente. 
    * _Borde_ : si tiene borde, su tamaño, estilo y color.
    * _Radio_ : si se van a redondear las esquinas. 
    * _Relleno_ : hace referencia al relleno por todos los lados del elemento. (6) Parametría: al seleccionar un elemento y desplegar el apartado de parametría veremos una serie de opciones de configuración del elemento. Las opciones aparecen en función del elemento que vayamos a editar. Por ejemplo, continuando con la captura del input de arriba, vemos que aparecen las siguientes opciones:

  * _Id_ : campo identificador del elemento no modificable.
  * _Requerido_ : indica si el elemento será obligatorio que contenga valor.
  * _Solo lectura_ : indica si el elemento será o no editable.
  * _Enfocable_ : indica si se podrá acceder al elemento mediante pulsaciones de tabulador o intro. Esta propiedad está disponible desde la versión 4.4.2300 hotfix 24 y únicamente para componentes de tipo Ahora menú.
  * _Descripción_ : indica la descripción del elemento, esta descripción se utiliza para identificar visualmente al componente en otros aspectos de la edición, como por ejemplo, en la sección de "Esquema del modelo".
  * _Nombre_ : indica el nombre del elemento que llegará a la base de datos, por ejemplo, en el formulario de alta de cliente si queremos que este input represente el _"IdCliente"_ será en el name donde se tendrá que poner _"IdCliente"_.
  * _Valor_ : valor del elemento. Puede ser estático: "00001" o asignar una variable con el signo arroba (@) delante. Continuando con el ejemplo del IdCliente anterior, si en valor indicamos "_@IdCliente_ " obviará el campo _name_ y utilizará el valor con la variable _@IdCliente_ como campo enlazado de los datos de Ahora TPV para la información de la base de datos. También se puede asignar variables de objetos de la aplicación con el formato _"@nombreObjeto.NombrePropiedad"_. Un ejemplo podría ser acceder a la propiedad _IdCaja_ del objeto _"Caja"_. Esto lo haríamos indicando el siguiente valor: _"@Caja.IdCaja"._
  * _Label_ : Texto de la etiqueta del elemento.
  * _Tipo:_ Tipo de dato del elemento. (Texto, Número, Cantidad, Descuento, Precio, Teléfono, Email, Código postal, DNI, URL o contraseña). 

  

Por último en la parte inferior derecha del editor encontramos tres botones: Guardar, Eliminar y Clonar.

  

![](../../docs_assets/images/E0D0oNFaxV_3OFFRUOJ93a8iVFrigE667w.png)

  

  * El botón Guardar guardará el modelo actual en la base de datos.
  * El botón Eliminar solo aparece cuando estemos editando modelos personalizados ya guardados y eliminará el modelo en cuestión.
  * El botón Clonar permite crear un modelo totalmente idéntico al actual pero sin estar vinculado al modelo original estándar. Esta utilidad es especialmente útil para partir de un modelo existente a la hora de crear modelos personalizados independientes, ahorrando el trabajo de partir de una pantalla en blanco.

  

## Novedades: Menú Contextual

  

Otras novedades del diseñador de documentos son las opciones de menú contextual que aparecen al pulsar el botón derecho del ratón sobre un componente del diseño previamente seleccionado.

Estas opciones son: configuración extendida, copiar nodo, cortar nodo, pegar nodo(cuando se ha copiado o cortado aparece habilitada) y eliminar nodo seleccionado.

  

![](../../docs_assets/images/wGtNbzkon8PeWu8mrWovd-F1tIVOHHFGTw.png)

  

Se puede copiar o cortar desde un único elemento hasta una sección completa, agilizando así el diseño de nuestros documentos y modelos.

  

Al pulsar sobre la opción configuración, se abre una ventana con la configuración extendida que permite editar la descripción, el nombre y la etiqueta y también algo muy importante, añadir condiciones que permitirán que se habilite o deshabilite el componente.

  

![](../../docs_assets/images/V6sy9jTgtbEaotS7gApQUoV8ppJF2d33Ug.png)

 * NOTA: Para conocer como utilizar las condiciones, puedes consultar el siguiente artículo [TPV condiciones](TPV%20-%20Condiciones.md).

 *

## Novedades 4.4.2400.72: Bordes

  

En la versión 4.4.2400.72 se introduce la opción de modificar la visualización e impresión de los bordes de los controles de tablas. 

  

Toda sección del modelo de impresión que puede tener más de una línea se construye usando componentes de tabla editables (Líneas de tickets, Líneas de descuentos, Líneas de IVA's, etc.). Se puede acceder a la edición desde el menú contextual del propio componente, en la opción Configuración.

  

![](../../docs_assets/images/Ec2SaWz5Ucl4C8whcNOCPCJeFbLwEoqBsg.png)

  

En la ventana de configuración se ha añadido un nuevo mantenimiento de bordes, permitiendo modificar la apariencia tanto del borde de la tabla, como de la cabecera o de las filas de la misma. De esta forma, se puede eliminar las líneas que ya se imprimen por defecto, o incluso añadir nuevas o cambiarla por líneas discontinuas o punteadas.

  

![](../../docs_assets/images/34iFZWjsOgArbSMM-qW5QNMVjXM5omlxbg.png)

  

El resultado final es la impresión de los modelos con el borde definido en la personalización.

  

![](../../docs_assets/images/3fpRabH41awrhOjGn-V8jZDZzHirg4X3zA.png)

## Novedades 5.0.0.4: Tipo de fuente

  

En la versión5.0.0.4 se introduce la opción de cambiar el tipo de letra de los documentos imprimibles y se añade tanto en los documentos imprimible como en los Modelos plantillas con la estructura básica .

  

Para acceder a la edición del tipo de fuente del ticket, tan solo será necesario seleccionar el frame del ticket, que siempre aparecerá como primer elemento en el apartado "esquema del modelo".

  

![](../../docs_assets/images/ec0qVRoUGpFy4jysfatdGp4pxTZ6KBnBwQ.png)

  

Una vez seleccionado, desplegar el apartado Diseño ->Tamaño y fuente. Es entonces cuando podremos localizar el desplegable que contiene los tipos de letra disponibles para el ticket.

  

![](../../docs_assets/images/xbP-KSDRBhsF796-RKOnQsy4x11HHlcL1A.png)

  

Una vez seleccionado el tipo de fuente deseado para el ticket, bastará con guardar el documento (modelo imprimible) para poder imprimirlo con esta letra.

  

NOTA: Si se requiere de otro tipo de letra que no se encuentre en el desplegable, será necesario contactar con nosotros para una posible integración en el desplegable.

  

Junto al botón "Nuevo" encontraremos la opción de "Plantillas" el cual al pulsarlo aparecerá una ventana emergente que nos mostrará las plantillas disponibles para el tipo de diseño que queramos crear (Modelos/Documentos). 

Esta opción solo se encuentra disponible cuando no tenemos cargado ningún diseño guardado previamente. 

  

  

![](../../docs_assets/images/ps96dush1NpsGcJv0XJBxnWJ1pBrD-EsbQ.png)  

  

## Ejemplos

  

### Ejemplo 1 condiciones

Un ejemplo rápido de uso de condiciones es el que tiene aplicada la sección del código QR, la aparición de esta sección está condicionada a la activación de parámetro de Tickte BAI.

  

![](../../docs_assets/images/Dc__Q2pUxYeIPWtkj9KkTyQskyjEAUrqHQ.png)

  

### Ejemplo 2 edición documento estándar

En este ejemplo se va a editar el documento estándar de Factura simplificada. De esta forma partimos de una base para no tener que estar añadiendo y diseñando todas las secciones. En el ejemplo se va a cambiar el tamaño y el color del nombre de la empresa.

  

Se selecciona el componente que carga el nombre de la empresa, y desde la sección diseño-> Tamaño y fuente se modifica.

  

![](../../docs_assets/images/JBv6RYXFJ3hclJoEt5-5qTR0MfJzFfZfCg.png)

  

Al guardar estos cambios pulsando el botón guardar de la parte inferior, se genera de forma automática un personalizado y se queda en estado activado. De esta fomra nuenca se puede modificar ni eliminar el documento estándar.

  

 * IMPORTANTE: El documento estándar de factura simplificada cumple con la normativa legal vigente, mostrando todos los datos requeridos en dicha normativa. La Empresa se exime de cualquier tipo de responsabilidad originado por la eliminación o manipulación de algún campo requerido en esta normativa.

 *

### Ejemplo 3 clonar documento

  

Para clonar un documento se debe seleccionar el documento a clonar y pulsar sobre el botón clonar de la parte inferior de la sección de edición.

![](../../docs_assets/images/RP6e3L969MXnjCyPgPAuIE9dWyKl5i8WHQ.png)

  

Al pulsar sobre este botón, el sistema muestra un aviso en pantalla indicando lo siguiente:

  

![](../../docs_assets/images/SfSIKhVOSAvcIYNbMzzmO6ov2xy-ZuTJFg.png)

  

Si vamos al desplegable de modelos, se puede localizar desvinculado de la familia/sección donde se encuentra la factura simplificada y el personalizado de la factura estándar realizado en el ejemplo anterior.

  

![](../../docs_assets/images/gjclFSIYGQ75PjtxJNCDVjwdO3iRRvzG7A.png)

  

### Ejemplo 4 creación documento nuevo

  

En este ejemplo se va a proceder a la creación de un documento nuevo, un documento de anticipo de cliente desde cero.

  

En primer lugar se pulsa sobre el botón "+ Nuevo" , situado en la parte superior de la zona de edición.

  

![](../../docs_assets/images/U0RDSDGPCwCb_cu_6RjQbPfvipA3h3D1sQ.png)

A continuación se deben rellenar los datos del modelo que nos aparecen vacíos (imagen izquierda) y se pueden rellenar así (imagen derecha).

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 50.0000%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290419097" src="../../../docs_assets/images/cdyuvegOsYd_Ddla3bDf5K9ibeImSP5IJw.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto; display: block; float: none; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 265px;'/></td><td style="width: 50.0000%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290429907" src="../../../docs_assets/images/U4gx5y0RWloBXd3yrejBKUKbhcDlScccLw.png" style="width: 240px;"/></td></tr></tbody></table>

 

  

En el origen de datos se ha elegido uno del desplegable de clientes que pertenece al estándar.

  

![](../../docs_assets/images/IygYqTsHxdPdMpxdmrapWUIdkngcgdAqFA.png)

  

También se puede crear uno personalizado si es que lo hemos preparado, pulsando sobre el botón + en la sección origen de datos.

  

![](../../docs_assets/images/F-eynkb795fXH88aiJkzxE2mxU1EJa1qbw.png)

  

  

Abre una ventana para introducir el origen de datos nuevo. Se rellenará de la siguiente manera.

  

![](../../docs_assets/images/bYJ8TBvPhJIACd4VZz39EsLTQDd21gxKZg.png)

 * NOTA: Para saber mas acerca de los orígenes de datos consulta el siguiente artículo [TPV - Orígenes de datos](TPV%20-%20Orígenes%20de%20datos.md).

 *

Si ya se ha definido un origen de datos y se quieres visualizar o modificar, se pulsa sobre el icono con forma de pieza de puzzle.

  

![](../../docs_assets/images/83cXf-U2n_zlI9bICuG11YiCPa0euo1Ncw.png)

  

  

Este nos abrirá la configuración del origen d datos.

  

![](../../docs_assets/images/OeNQjOhICn3ygwjnQvHW_KzxamSvUQZ10w.png)

  

A continuación vamos a pasar al diseño del documento anticipo, en primer lugar se selecciona el Frame ticket, hemos pensado en estructurarlo de forma estándar como en una Web, dividiéndolo en tres secciones principales: Cabecera, cuerpo y pie. Dentro de cada una estarán los componentes que servirán para poblarlo de datos.

  

En la cabecera queremos añadir: el logo, la empresa, la dirección, población el CIF, la fecha del anticipo y la caja. Para ello se añade un componente de imagen, un componente de título y un label. 

  

Se puede diseñar todo el documento y a posteriori en la sección de parametría darle los valores, pero para ir viendo resultados en el momento se añadirán los valores de parametría según añadamos el componente.

  

El primer label se le indica en la sección de parametría el nombre, la descripción y el valor @Empresa. Este valor corresponde al nombre de la empresa en la vista del origen de datos cargado.

  

![](../../docs_assets/images/3mD9znJee3tIeOWmIfZLaoG-aqCjxKDeCw.png)

  

El esquema del modelo va tomando esta forma de árbol bien organizado.

  

![](../../docs_assets/images/ZEPcd3_vISz5o-bxB45hKnpxxjO5YA1VtQ.png)

Según los datos que hemos planteado añadir en la cabecera, necesitamos 5 label y un componente de tipo input. Vamos a utilizar la funcionalidad que nos da el menú contextual para copiar y pegar y así no tener que ir añadiendo cada label desde la zona de edición, de esta forma ahorramos tiempo y en poco segundos tenemos los 5 labels dentro de nuestra estructura.

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 31.229%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290454858" src="../../../docs_assets/images/AL7dX205rDdFi2YCPCNwKjvP1J7PpaIp4g.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto; display: block; float: none; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 250px;'/> </td><td style="width: 68.6317%;"><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290454834" src="../../../docs_assets/images/ZHvrjD8W7MsJXNW57Igc_lAcj1EphasS2A.png" style="width: auto;"/></td></tr></tbody></table>

 

En la sección de parametría ya hemos puesto los valores y se muestran en el diseño de esta forma. Ahora solo queda aplicarle el estilo para que los labels no salgan montados en la impresión.

  

![](../../docs_assets/images/uGQZBBWjKIbQq44plWBuPLp-q_NtaQbmCQ.png)

  

Antes de darle el diseño, vamos a añadir una sección mas en la cabecera y pondremos todos los labels dentro, así le daremos el estilo a la sección y lo aplicará a todos los labels mas rápido. nuestro esquema quedaría así.

  

![](../../docs_assets/images/Q-TfrnW2PDVbu4asD6BKt4oEB88ywBrNmA.png)

  

  

En la zona de edición nos dirigimos a Diseño y con la sección seleccionada, aplicamos la siguiente configuración de estilo que hará que los labels se posicionen uno debajo de otro. 

  

![](../../docs_assets/images/8HIcZl5P9a8wdq_of29NEU9wfyUHJU6hWg.png)

  

Si se quiere que estén en línea y vayan saltando a la línea de debajo según ocupen espacio se elige esta otra configuración

  

![](../../docs_assets/images/c44rBhay7-1OtCA_p-4NtweFVkKCg30Npw.png)