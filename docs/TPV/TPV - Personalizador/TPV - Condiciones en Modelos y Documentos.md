# TPV - Condiciones en Modelos y Documentos

Las condiciones se integran en AHORA TPV desde la versión 4.4.2400.24 , se utilizan en eldiseñador de documentos y en todos los modelos utilizados en el diseñador para aplicar condiciones que permitan la aparición y desaparición de componentes como son los campos o áreas del modelo.

  

Para acceder a la funcionalidad Condiciones y comenzar a aplicarlas, es necesario tener abierto el modelo o documento al que se le van a añadir las condiciones, seleccionar el componente o sección donde se van a aplicar y acceder a la configuración extendida a través del menú contextual.

  

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 50.0000%;">Ejemplo de acceso a través de selección de sección en documento.<img class="fr-fic fr-fil fr-dib" data-attachment="[object Object]" data-id="2043290761792" src="../../../docs_assets/images/iZs-nyUnX3EsBzGuBFdYSD0LNYfMfmuWfA.png" style='box-sizing: border-box; border: 0px; vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 320px;'/></td><td dir="ltr" style="width: 50%; vertical-align: top;">Ejemplo de acceso a través de selección en componente de modelo.<br/><img class="fr-fic fr-fil fr-dib" data-attachment="[object Object]" data-id="2043290762333" src="../../../docs_assets/images/mY1greQUTK_VOTKEJozvUR-Vq6PYL6f-Tg.png" style="width: auto;"/></td></tr></tbody></table>

 

  

  

Al pulsar sobre la opción configuración, se abre una ventana con la configuración extendida que permite editar la descripción, el nombre y la etiqueta y también algo muy importante, añadir condiciones que permitirán que se habilite o deshabilite el componente. 

  

![](../../docs_assets/images/_SHyXBcZDDNRD-HI_sw_UCjuYPI2FvvMRw.png)

  

Se pulsa sobre el botón naranja Condiciones y se abre la siguiente pantalla. Esta pantalla se divide en dos áreas , la cabecera en la parte superior donde se encuentran la fórmula aplicada que evalúa si es correcta la condición y los botones, y la parte central con la grid donde se establecen las condiciones.

  

La pantalla una vez cumplimentada presenta el siguiente aspecto. A continuación de la imagen se explican cada una de la áreas y columnas que componen la grid.

![](../../docs_assets/images/0QRiYf_jYuJeSB1itwd4JlfhBnzjoLlUCA.png)1 \- Fórmula: Expresión grafica de la configuración de la formula en formato SQL, esta evalúa mediante el campo Test la condición aplicada encadenando los operadores lógicos AND y OR establecidos. El resultado es una marca al final de la fórmula. 

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 50.0000%;"><span dir="ltr" style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-weight: 400; text-align: left; text-indent: 0px; display: inline !important;'>Marca con el símbolo en verde si es correcta</span> <img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290789682" src="../../../docs_assets/images/RfDuNgOtwm-qO0bivyvBrvs8dzVDuhMLpA.png" style="width: auto;"/></td><td dir="ltr" style="width: 50.0000%;">Marca c<span dir="ltr" style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-weight: 400; text-align: left; text-indent: 0px; display: inline !important;'>on el símbolo rojo si es incorrecta</span><br class="Apple-interchange-newline"/><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290789535" src="../../../docs_assets/images/xOdao1aENJC4uK1Sox_jIH0V3WCDA_khfg.png" style='box-sizing: border-box; border: 0px; max-width: 100%; cursor: pointer; padding: 0px 1px; margin-bottom: 5px; margin-left: 0px; display: block; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-weight: 400; text-indent: 0px; width: auto;'/></td></tr></tbody></table>

 

  

NOTA: En caso de añadir un valor con el símbolo @ como en la propiedad, la fórmula puede ser correcta, pero no será posible evaluarla. Ej. (@Caja.Idcaja = @Ticket.IdCaja)

  

2 - Botones: situados en la parte superior derecha para añadir o eliminar propiedades a la condición. 

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 50.0000%;"><span dir="ltr" style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;'>Añadir</span> <img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290793506" src="../../../docs_assets/images/6bfjnJ5TomAADVD1yvRH9o4BX3PLu_6Z0A.png" style="width: auto;"/></td><td dir="ltr" style="width: 50.0000%;"><span dir="ltr" style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;'>Eliminar </span> <img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290793564" src="../../../docs_assets/images/hkhflAg6rZm065xnTzSNGWX8Deuxf4hndA.png" style="width: auto;"/></td></tr></tbody></table>

 

  

3 - Grid: donde se insertan las condiciones. La grid está formada por 9 columnas que se explican en la tabla a continuación.

  

<table style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 17.5487%;"><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290787688" src="../../../docs_assets/images/A1uG0Tooox-CW4Ff-wfnDKYOnHcVpSDS4g.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: auto;'/></td><td dir="ltr" style="width: 82.1727%;">Columna drag&amp;drop para modificar la ordenación de los elementos que componen la formula.<br/>Al seleccionar este icono sin soltar el click del ratón, se puede mover la línea arriba y abajo para cambiar el orden de la misma.</td></tr><tr><td dir="ltr" style="width: 17.5487%;"><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290787736" src="../../../docs_assets/images/pjr52LjbD0LP8XMu5RB44T2O6rxQlnQAZg.png" style='box-sizing: border-box; border: 0px; vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 57px;'/> <img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290787760" src="../../../docs_assets/images/lsHGpCk7FdNv-yA9RX6jNr2uGkN71XaENg.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: auto;'/> </td><td dir="ltr" style="width: 82.1727%; vertical-align: top;">Columna que marca donde empieza el paréntesis. <span style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;'>Para añadirlo se pulsa sobre el paréntesis hasta que este modifique su color.</span><br/><br/>Si el icono de paréntesis está de color gris, significa que no hay paréntesis introducido.<br/><br/><br/>Si está en color azul significa que se encuentra añadido.<br/></td></tr><tr><td dir="ltr" style="width: 17.5487%;"><img class="fr-fic fr-fil fr-dib" data-attachment="[object Object]" data-id="2043290787808" src="../../../docs_assets/images/DK-HmkbNlKQ6fsg18bgl4YhMLaYZ3EPAdw.png" style='box-sizing: border-box; border: 0px; vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: auto;'/></td><td dir="ltr" style="width: 82.1727%;">Columna de Propiedades en la que se configuran las variables a las que queremos acceder.<br/></td></tr><tr><td style="width: 17.5487%;"><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290787660" src="../../../docs_assets/images/euTmUgUFGh_ole1WeL52nJAUG7sJ4YCpFQ.png" style="width: auto;"/></td><td dir="ltr" style="width: 82.1727%;">Columna de configuración de comparadores (=/&lt;&gt;/&lt;/&gt;)<br/></td></tr><tr><td style="width: 17.5487%;"><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290788035" src="../../../docs_assets/images/t5gfZKnIYvNG2P_ANr4xX8SOTIEnSLjP9w.png" style="width: auto;"/></td><td dir="ltr" style="width: 82.1727%;">Valor de comparación, también puede ser una variable ejem(@Caja.Idcaja = @Ticket.IdCaja).<br/><span dir="ltr" style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;'>En caso de añadir un valor con el símbolo @ para indicar una variable, la fórmula puede ser correcta, pero no será posible evaluarla.</span><br/></td></tr><tr><td style="width: 17.5487%;"><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290788135" src="../../../docs_assets/images/U528Ti7-DmyYF5irgETORi87UzQYxT4bSQ.png" style="width: auto;"/></td><td dir="ltr" style="width: 82.1727%;">Tipo de datos de los datos que compararemos.<br/></td></tr><tr><td style="width: 17.5487%;"><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290788290" src="../../../docs_assets/images/hcAPTK8k-c_o9ej0lHkWFyJmJdCSpE5mCw.png" style="width: auto;"/><br/><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290788371" src="../../../docs_assets/images/k6-G1kbKnY95uc-zA9c0q8bRQmlW9g1lqg.png" style="width: auto;"/></td><td dir="ltr" style="width: 82.1727%; vertical-align: top;">Cierre de paréntesis. <span style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;'>Para añadirlo se pulsa sobre el paréntesis hasta que este modifique su color.</span><br/><br/>Si el icono de paréntesis está de color gris, significa que no hay paréntesis introducido.<br/><br/><br/>Si está en color azul significa que se encuentra añadido.<br/></td></tr><tr><td style="width: 17.5487%;"><img class="fr-fic fr-dib fr-bordered fr-fil" data-attachment="[object Object]" data-id="2043290788547" src="../../../docs_assets/images/u9NPRRWcwkJHCI0btkPko00JFkI1dNYYyA.png" style="width: auto;"/><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290788697" src="../../../docs_assets/images/OtWw_xYG0T020ib1IaYFYaQOQwpoZoel6Q.png" style="width: auto;"/></td><td dir="ltr" style="width: 82.1727%;">Columna para configurar el operador lógico que se empleará en la unión de columnas <strong><span dir="ltr" style="color: rgb(44, 130, 201);">(Y/O) (&amp;&amp;/||)(AND/OR)</span></strong><br/></td></tr><tr><td style="width: 17.5487%;"><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043290789035" src="../../../docs_assets/images/9iIIfP2Z6pIGKif115VqWcpgo0n6AHkMow.png" style="width: auto;"/></td><td dir="ltr" style="width: 82.1727%;">Columna informativa de test que simula el valor de la columna de Propiedades.<br/></td></tr></tbody></table>

 

  

Si no tiene ninguna condición presenta el siguiente aspecto.

  

![](../../docs_assets/images/TluI4X275BoNvvcfWO7EisQf0I7WuoG07A.png)

  

Ejemplo de condición aplicada en Documento

  

Un ejemplo rápido de uso de condiciones es el que tenemos en el Ticket de Factura simplifica, la condición la tiene aplicada la sección del código QR, la aparición de esta sección está condicionada a la activación de parámetro de Ticket BAI.

  

Se selecciona la sección que contiene el descriptivo y el código QR.

  

![](../../docs_assets/images/62TbHmeLFyWj_a1VV2DW-XYnz1J2GBvHPg.png)

  

Se añade la condición y se comprueba la fórmula. El guardado se realiza de forma automática, para cerrar la ventana de condiciones, se pulsa fuera de la ventana y se cierra.

  

![](../../docs_assets/images/kt8vBUdHRaRzvKwKoXU_mCPUDXS1EGITHA.png)

  

Ejemplo de condición aplicada en Modelo

  

En este ejemplo se va a poner la condición en la sección del modelo alta de clientes. Se requiere por privacidad del cliente Antonio que si el campo cliente tiene un valor determinado, no se muestre la sección donde se encuentra la dirección, código postal, ciudad, provincia y país.

  

En primer lugar se abre el modelo, se selecciona la sección y a través del menú contextual se accede a la configuración avanzada donde se encuentra el acceso a las condiciones.

  

![](../../docs_assets/images/M8a9gDig0eR7-Rl3otAaDEe4gwrKy0ZCHg.png)

  

Pulsar sobre el botón condiciones.

![](../../docs_assets/images/ww18hWSmMEr8hOn_kdmjk2qmA8-MAfrhFw.png)

  

Se establece la condición. si el nombre del cliente coindice con Antonio, la sección se oculta.

  

![](../../docs_assets/images/0aKBwRMf6h45rc98wY2sdXsRIr2cHzru6w.png)

  

Se cierra la ventana de condiciones pulsando fuera de la misma y se guarda el modelo.

  

Este es el resultado al abrir el modelo Alta de cliente.

  

![](../../docs_assets/images/kkPPh5MY8uAUW3D8k3NumQ8aXE3eVT2cDQ.png)