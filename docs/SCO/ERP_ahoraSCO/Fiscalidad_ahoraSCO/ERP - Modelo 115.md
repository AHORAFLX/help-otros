# ERP - Modelo 115

Introducción

Mensual o trimestralmente, la AEAT nos reclama la presentación de este modelo fiscal, si es el caso, en el que tenemos que detallar las retenciones practicadas sobre arrendamientos o subarrendamientos de inmuebles.

En nuestro ERP, este modelo obtiene los datos mediante las facturas de acreedor.

  

Enlace al vídeo del circuito:[ _Modelos 111, 115 y 349 | AHORA ERP v. 442100 | Webinar_](https://youtu.be/SDeLP3GWkik)

  

<table style='border: medium; border-image: none; width: 750px; color: rgb(24, 50, 71); text-indent: 0px; font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif; font-size: 13px; font-weight: 400; border-collapse: collapse; cursor: default; max-width: 100%; box-sizing: border-box; border-spacing: 0px; empty-cells: show;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175); width: 749px;"><p data-identifyelement="463" style="text-align: justify; line-height: 16.05px; font-family: Calibri,sans-serif; font-size: 15px; margin-bottom: 8pt; margin-left: 0cm; word-break: normal; box-sizing: border-box; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif; font-size: 13px;">Como novedad, en la versión 4.4.2200 Hotfix 7 podemos utilizar las retenciones ya en las líneas de pedido y llevarlas hasta la factura de compra. <span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif; font-size: 13px;">Estas retenciones se llevarán al resumen de retenciones, desde donde el modelo 115 las incluirá en sus cálculos.</span></span></p></td></tr></tbody></table>

 

  

  

Objetivo

El objetivo del presente documento es establecer cómo se van a introducir los datos, de forma que la generación del modelo pueda obtenerlos y cómo generar el propio modelo desde el programa.

  

  

Plazo de presentación

En función de las características de la empresa, este modelo puede presentarse mensual o trimestralmente:

  * Declaración mensual (Grandes empresas): Durante los veinte primeros días naturales del mes siguiente al periodo de declaración mensual que corresponda, excepto la declaración del mes de julio, que se presentará durante el mes de agosto y los veinte primeros días naturales del mes de septiembre inmediatamente posterior (*).
  * Declaración trimestral: Durante los veinte primeros días naturales de los meses de abril, julio, octubre y enero, por las retenciones e ingresos a cuenta que correspondan al trimestre natural inmediato anterior.

(*) Según la legislación vigente en el momento de la redacción de este documento.

  

  

Modelo 115 en el ERP

 * Operativa

Tal y como hemos visto en la introducción, este modelo va a obtener los datos necesarios para su cálculo a partir de las facturas de acreedor introducidas en el programa.

  

_Pero desde la versión 4.4.2200 con Hotfix 7, ya es posible utilizar las retenciones en líneas de documentos para generar facturas de proveedor que se tengan en cuenta en los modelos fiscales, asociando a dichas líneas la correspondiente referencia catastral.._

_Podemos ver esta última funcionalidad y su configuración en el artículo[ERP - Retenciones de IRPF en líneas de documentos](ERP - Retenciones de IRPF en líneas de documentos.md)._

  

Configuración de la retención.

Estas facturas de acreedor incorporarán una retención del tipo  _Servicios profesionales_ , la cual se generará desde la opción  _Retenciones_ en el menú de  _Mantenimientos_ , tal y como podemos ver en la imagen inferior.

  

![](../../../docs_assets/images/ZH1Vjs2AgxtXYr1P9Tq17OwbQd57eZUcsw.png)

  

Siguiendo la imagen anterior, los pasos para dar de alta o configurar una retención del tipo  _Servicios profesionales_ serían:

  1. Abrir el combo  _Tipo_ Retención y
  2. Seleccionar la opción  _Alquileres_ , correspondiente a la demarcación tributaria a la que pertenecemos.
  3. Introducir el porcentaje de la retención a efectuar en la retención que estamos generando.
  4. Informar la subcuenta contable a la que llevaremos las retenciones generadas en la recepción de un servicio.
  5. Informar la subcuenta contable a la que llevaremos las retenciones que nos efectúen al prestar un servicio.
  6. Descripción de la retención que estamos configurando, para poder distinguirla durante la selección de la misma desde una factura.
  7. Activamos el check IRPF, para que esta retención se tenga en cuenta al calcular un modelo de IRPF.

  

  

Creación de la factura

La creación de una factura para que se incluya en este modelo, pasa por la utilización de una retención como la configurada en el punto anterior.

  

Desde la opción  _Factura Acreedor_ en el menú  _Nuevo_ , generaremos una factura de acreedor, en la que, una vez introducidos el acreedor (1), su número de factura (2) y la fecha de la misma (3), pasaremos a informar el importe de la base sobre la que calcularemos la retención (4), en el combo (5) seleccionaremos la retención que hemos configurado anteriormente mediante la descripción que introdujimos al configurarla (6).

  

![](../../../docs_assets/images/d838k2HmzqPUFgXN_XSvUOfEbA9b-Q3QgA.png)

Una vez indicada la retención a practicar, procederemos a asociar la  _Referencia catastral_ del inmueble en cuestión. Dato que necesitaremos para generar el modelo 180 anual.

  

![](../../../docs_assets/images/7dCF7wYBYVqROlniRwveRrstfXQQVIvOSw.png)

  

A continuación, terminaremos de rellenar la factura y la actualizaremos en su momento para que, al calcular el modelo en cuestión, esta se tenga en cuenta.

  

  

Referencia catastral

La Referencia catastral es el identificador oficial y obligatorio de los bienes inmuebles. Consiste en un código alfanumérico que es asignado por el Catastro de manera que todo inmueble debe tener una única referencia catastral que permita situarlo inequívocamente en la cartografía catastral.

Como ejemplo, para la siguiente referencia 9872023VH5797S0001WX tenemos la siguiente información:

  

<table border="1" cellpadding="0" cellspacing="0" style="border: medium; border-image: none; border-collapse: collapse; cursor: default; max-width: 100%; box-sizing: border-box; border-spacing: 0px; empty-cells: show;"><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175);" width="19.29%"><p style="line-height: 18px; font-size: 13px; margin-bottom: 0px; margin-left: 0px; word-break: normal; box-sizing: border-box; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-size: 13px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Finca o parcela</span></span></p></td><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175);" width="19.29%"><p style="line-height: 18px; font-size: 13px; margin-bottom: 0px; margin-left: 0px; word-break: normal; box-sizing: border-box; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-size: 13px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Hoja de plano</span></span></p></td><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175);" width="33.39%"><p style="line-height: 18px; font-size: 13px; margin-bottom: 0px; margin-left: 0px; word-break: normal; box-sizing: border-box; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-size: 13px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Identificador del inmueble</span></span></p></td><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175);" width="28.01%"><p style="line-height: 18px; font-size: 13px; margin-bottom: 0px; margin-left: 0px; word-break: normal; box-sizing: border-box; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-size: 13px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">Caracteres de control</span></span></p></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175);" width="19.29%"><p style="line-height: 18px; font-size: 13px; margin-bottom: 0px; margin-left: 0px; word-break: normal; box-sizing: border-box; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-size: 13px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">9872023</span></span></p></td><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175);" width="19.29%"><p style="line-height: 18px; font-size: 13px; margin-bottom: 0px; margin-left: 0px; word-break: normal; box-sizing: border-box; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-size: 13px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">VH5797S</span></span></p></td><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175);" width="33.39%"><p style="line-height: 18px; font-size: 13px; margin-bottom: 0px; margin-left: 0px; word-break: normal; box-sizing: border-box; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-size: 13px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">0001</span></span></p></td><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175);" width="28.01%"><p style="line-height: 18px; font-size: 13px; margin-bottom: 0px; margin-left: 0px; word-break: normal; box-sizing: border-box; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-size: 13px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;">WX</span></span></p></td></tr></tbody></table>

 

  

Para obtener la referencia catastral del inmueble, realizaremos una consulta en la página web del catastro [https://www1.sedecatastro.gob.es](https://www1.sedecatastro.gob.es/), en el buscador de inmuebles. Donde obtendremos todos los datos necesarios para proceder a dar de alta esta referencia en el ERP.

  

![](../../../docs_assets/images/h72fU8d0k_4LvNBCrU08tY8q_B5xQTRj1w.png)

  

  

![](../../../docs_assets/images/D9tzrFqGOOmx4LKNaC_QVDA3iy3nFK0DXg.png)

  

![](../../../docs_assets/images/eUxaNiZ5RF6PBJIU3qjqhNjaAJAjJ90gUw.png)

  

  

Una vez obtenidos estos datos, abriremos en el ERP la colección  _Referencia Catastral_ y procederemos a dar de alta la referencia que acabamos de consultar.

![](../../../docs_assets/images/AbjGrrUnhjq2x69iCz6TAPhSiNUV6o2kqg.png)  

  

  

  

Generación del modelo. Cálculo.

 * NOTA : Debido a las actualizaciones y modificaciones que incorpora la AEAT en las definiciones de los modelos fiscales, de forma regular se van añadiendo nuevas definiciones de los modelos en AHORA ERPy por ello como última definición del modelo del ejemplo es susceptible a futuros cambios.

 *

  

Para generar el modelo fiscal, seguiremos los pasos indicados en el documento [ _ERP - Obtención de los modelos fiscales_](ERP%20-%20Obtención%20de%20los%20modelos%20fiscales.md) , seleccionando el  _Modelo 115_ y procediendo como se indica en dicho documento para obtener este modelo.

![](../../../docs_assets/images/TmbRV60M7SFLrr-gM6RcNo6sbVFAENuShg.png)

  

  

Una vez generado el modelo, desde el menú  _Modelo_ (1), procederemos al cálculo de los datos a incluir en el mismo mediante la opción  _Calcular_ (2) de dicho menú. Obteniendo el modelo calculado, en el que podemos ver en la pestaña  _Identificación_ (1) los datos de presentación del modelo. Indicando el  _Nombre del presentador_ (2) y el  _Tipo de declaración_ (3).

![](../../../docs_assets/images/3aRMxhb11IwxhXaMEk8To_IQKN8PL3wRig.png)

  

  

En la pestaña Liquidación (1), veremos el importe a ingresar con el modelo. Actualmente, no entra dentro de la funcionalidad del modelo el realizar declaraciones complementarias. Aunque la Casilla 4 ya está preparada para este tipo de declaración.

  

![](../../../docs_assets/images/051je-9HMEakWSQLoZx8gU70cXzFZ6sI1A.png)

  

  

En la pestaña  _Ingreso_ (1), informaremos la  _Forma de pago_ (2) y la  _Domiciliación IBAN_ (3) que utilizaremos al presentar el modelo.

![](../../../docs_assets/images/4H85X-NJN0QiBPguy6SHBJZApwIyp8_ssQ.png)

  

  

  

Generación del modelo. Validación.

  

Una vez informadas todas las retenciones, en la pestaña  _Totales_ , y validadas las mismas, desde el menú  _Modelo_ (1), pasaremos a validar el mismo mediante la opción  _Validar_ (2), para poder generar el fichero telemático que enviaremos a la Agencia Tributaria desde su página web.

![](../../../docs_assets/images/ACtxFh1XjWZhUJupdDxHdZlL6_XJMUdDHw.png)

  

  

  

Generación del modelo. Documento telemático

Actualmente, el documento telemático de este modelo no está disponible. Sin embargo, es posible imprimir el modelo en su formato oficial, para poder realizar su presentación mediante cualquier otro medio.

  

  

  

  

Recálculo del modelo

  

En el caso de querer recalcular este modelo, que todavía no haya sido presentado pero que ya esté validado, habiendo ya generado el fichero telemático, tendremos que repetir los pasos seguidos hasta la generación del fichero, pero de forma inversa.

  

Desde el menú  _Modelo_ (1), con la opción de menú  _Deshacer validación_ (2) procederemos a eliminar la validación del modelo y así activaremos la opción  _Deshacer cálculo_ (3). Utilizando esta última opción, dejaremos el modelo en un estado tal que nos permita volver a calcularlo, incluyendo las facturas actualizadas desde el último cálculo.

  

![](../../../docs_assets/images/ESnwvp5r14_jziIIIu0922uW9ZAPsZ6xcA.png)