# TPV - CONECTIVIDAD - 2º visor

Desde la versión 4.42200 se continua ampliando el área de conectividad de AHORA TPV, se implementa la funcionalidad de conectar el dispositivo segundo visor. 

Este dispositivo se conecta a través de puerto COM al PC o TPV y funciona como una impresora de texto por pantalla.

  

![](../../docs_assets/images/QH7jP9tb91DoCideuNUO6vletKDsN6zHKw.png)

  

```vb
Prerrequisitos.
```
Desde el Hotfix 4.4.2300.4 1 se ha modificado el juego de instrucciones del visor para adoptar el estándar de comunicación de EPSON. Esta modificación era absolutamente necesaria para compatibilizar al máximo la visualización de la TPV con el uso de los visores más comunes del mercado.

A partir de esta versión, por tanto, es necesario que el visor respete una serie de prerrequisitos:

  * Compatibilidad con la lista de comandos EPSON
  * Visor de 20x2, 22x2 o 24x2

  

Conexión y encendido del visor.

Conectamos el visor al PC con el cable (cable de serie al puerto COM) y lo encendemos.

Iniciamos también el PC o TPV y abrimos la aplicación AHORA TPV si no está iniciada.

  

![](../../docs_assets/images/rgewL1rOdoAN3Ce6Vgv5BJJFo2vylHb96w.png)

  

Configuración en TPV

Ahora solo queda configurar el software TPV para enviar los datos que se mostrarán en el visor.

Accede al menú de configuración de visor desde el menú de la aplicación -> Pestaña configuración ->Despliega Segundo Visor.

![](../../docs_assets/images/67xu145X1pNXdnY-E2cjlxFZIO-U48_oIg.png)

Funcionamiento

Cuando se inserten un artículo en la línea de ticket mediante lector de código de barras, búsqueda o inserción directa, en el visor aparece en un texto con la descripción, cantidad y precio del artículo. 

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 50.0000%;"><img class="fr-fic fr-fil fr-dib" data-attachment="[object Object]" data-id="2043052699085" src="../../../docs_assets/images/S2hTJ5IgjuX5drDDPDiJdeobuxs_hxiOWw.png" style="width: 281px;"/></td><td style="width: 50.0000%;"><img class="fr-fil fr-dib" data-attachment="[object Object]" data-id="2043052699034" src="../../../docs_assets/images/nJaO_R-qWq2JU0SY_GEfiR5qoF7hXN6nsw.png" style="box-sizing: border-box; border: 0px; max-width: 100%; cursor: pointer; text-align: left; color: rgb(0, 0, 0); font-family: Calibri, sans-serif; font-size: 15px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 298px;"/></td></tr></tbody></table>

 

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 50%; vertical-align: top;"><span style="color: black;">Al cobrar aparece el total a cobrar.</span><br/><br/><img class="fr-fil fr-dib" data-attachment="[object Object]" data-id="2043052699485" src="../../../docs_assets/images/RpGxnPs8y5WqATilpHcDLQ0qjAiK6b8fFw.png" style='box-sizing: border-box; border: 0px; max-width: 100%; cursor: pointer; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: auto;'/></td><td style="width: 50%; vertical-align: top;"> P<span style="color: black;">or último una vez finalizada la venta aparece el total a devolver y el mensaje de despedida "Vuelva pronto".</span><img class="fr-dib" data-attachment="[object Object]" data-id="2043052699492" src="../../../docs_assets/images/cDuhSVDkXB1u033bT5ngXjhwZviBpu5GAw.png" style='box-sizing: border-box; border: 0px; max-width: 100%; cursor: pointer; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 265px;'/> </td></tr></tbody></table>

 

  

Mensaje Visor

  

Desde la versión 4.4.2400.84 existe la posibilidad de incluir un mensaje de bienvenida que se mostrará fijo siempre que no se realice otra acción como inserción, edición o borrado de líneas, o el propio cobro del ticket.

Este mensaje es editable por cada caja desde el configurador de la TPV.

  

![](../../docs_assets/images/vZDj8D8MpOaKVToBRtpfQqR5H36PDZtjdw.png)  

La visualización del mismo dependerá tanto de las acciones de finalización como de un temporizador que, si no se lleva a cabo ninguna otra acción, mostrará dicho mensaje para evitar que quede en blanco.

  * Al entrar en la TPV se mostrará el mensaje.
  * Al crear un ticket nuevo se mostrará el mensaje.
  * Al insertar, editar o borrar una línea no se mostrará el mensaje, quedando fija la última acción realizada para que el cliente pueda visualizarla.
  * Al cobrar un ticket se mostrará el mensaje predefinido de "Vuelva pronto", seguido del nuevo mensaje.
  * Al cambiar de ticket, borrar un ticket o cerrar la ventana de cobro sin cobrar, el visor se dejará en blanco y se iniciará el temporizador para mostrar el mensaje del visor en caso de que no se realice alguna acción más con el ticket activo.
  * Al cerrar la aplicación o hacer logout el visor quedará en blanco. El mensaje sólo se mostrará cuando la TPV esté en ejecución.

 * NOTA : es importante tener en cuenta que la TPV ni controla el tamaño del mensaje, ni tiene incluida la funcionalidad de mostrarlo en varias líneas o hacer scroll del mismo. Será el usuario que defina el mensaje el que debe asegurar que se visualice correctamente en una sola línea del mismo.

 *