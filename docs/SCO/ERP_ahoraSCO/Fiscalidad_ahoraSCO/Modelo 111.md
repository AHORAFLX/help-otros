# Modelo 111

Introducción

Mensual o trimestralmente, la AEAT nos reclama la presentación de este modelo fiscal, si es el caso, en el que tenemos que detallar las retenciones practicadas o los ingresos recibidos a cuenta por trabajo, actividades económicas, premios, ganancias e imputaciones.

En nuestro ERP, este modelo obtiene los datos mediante las facturas de acreedor o las imputaciones manuales en el mismo modelo.

Enlace al vídeo del circuito:[ _Modelos 111, 115 y 349 | AHORA ERP v. 442100 | Webinar_](https://youtu.be/SDeLP3GWkik)

  

<table style='border: medium; border-image: none; width: 750px; color: rgb(24, 50, 71); text-indent: 0px; font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif; font-size: 13px; font-weight: 400; border-collapse: collapse; cursor: default; max-width: 100%; box-sizing: border-box; border-spacing: 0px; empty-cells: show;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175); width: 749px;"><p data-identifyelement="463" style="text-align: justify; line-height: 16.05px; font-family: Calibri,sans-serif; font-size: 15px; margin-bottom: 8pt; margin-left: 0cm; word-break: normal; box-sizing: border-box; overflow-wrap: break-word;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif; font-size: 13px;">Como novedad, en la versión 4.4.2200 Hotfix 7 podemos utilizar las retenciones ya en las líneas de pedido y llevarlas hasta la factura de compra. <span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif; font-size: 13px;">Estas retenciones se llevarán al resumen de retenciones, desde donde el modelo 180 las incluirá en sus cálculos.</span></span></p></td></tr></tbody></table>

 

  

  

Objetivo

El objetivo del presente documento es establecer cómo se van a introducir los datos, de forma que la generación del modelo pueda obtenerlos y cómo generar el propio modelo desde el programa.

  

Plazo de presentación

En función de las características de la empresa, este modelo puede presentarse mensual o trimestralmente:

  * Declaración mensual (Grandes empresas): Durante los veinte primeros días naturales del mes siguiente al periodo de declaración mensual que corresponda, excepto la declaración del mes de julio, que se presentará durante el mes de agosto y los veinte primeros días naturales del mes de septiembre inmediatamente posterior (*).
  * Declaración trimestral: Durante los veinte primeros días naturales de los meses de abril, julio, octubre y enero, por las retenciones e ingresos a cuenta que correspondan

al trimestre natural inmediato anterior.

(*) Según la legislación vigente en el momento de la redacción de este documento.

  

Modelo 111 en el ERP

 * Operativa

Tal y como hemos visto en la introducción, este modelo va a obtener los datos necesarios para su cálculo a partir de las facturas de acreedor introducidas en el programa.

  

_Pero desde la versión 4.4.2200 con Hotfix 7, ya es posible utilizar las retenciones en líneas de documentos para generar facturas de proveedor que se tengan en cuenta en los modelos fiscales._

_Podemos ver esta última funcionalidad y su configuración en el artículo[ERP - Retenciones de IRPF en líneas de documentos](ERP - Retenciones de IRPF en líneas de documentos.md)._

  

  

Configuración de la retención.

Estas facturas de acreedor incorporarán una retención del tipo  _Servicios profesionales_ , la cual se generará desde la opción  _Retenciones_ en el menú de  _Mantenimientos_ , tal y como podemos ver en la imagen inferior.

![](../../../docs_assets/images/1LVgA7jVOJenXQ5c0EBgnUGS5znAfv4ybQ.png)

Siguiendo la imagen anterior, los pasos para dar de alta o configurar una retención del tipo  _Servicios profesionales_ serían:

  1. Abrir el combo  _Tipo_ Retención y
  2. Seleccionar la opción  _Servicios profesionales_.
  3. Introducir el porcentaje de la retención a efectuar en la retención que estamos generando.
  4. Informar la subcuenta contable a la que llevaremos las retenciones generadas en la recepción de un servicio.
  5. Informar la subcuenta contable a la que llevaremos las retenciones que nos efectúen al prestar un servicio.
  6. Descripción de la retención que estamos configurando, para poder distinguirla durante la selección de la misma desde una factura.
  7. Activamos el check IRPF, para que esta retención se tenga en cuenta al calcular un modelo de IRPF.

  

Creación de la factura

La creación de una factura para que se incluya en este modelo, pasa por la utilización de una retención como la configurada en el punto anterior.

Desde la opción  _Factura Acreedor_ en el menú  _Nuevo_ , generaremos una factura de acreedor, en la que, una vez introducidos el acreedor (1), su número de factura (2) y la fecha de la misma (3), pasaremos a informar el importe de la base sobre la que calcularemos la retención (4), en el combo (5) seleccionaremos la retención que hemos configurado anteriormente mediante la descripción (6) que introdujimos al configurarla.

![](../../../docs_assets/images/txD85uX7yENlu7E2_1q6fe2mDnbNiAg6HQ.png)  

A continuación, terminaremos de rellenar la factura y la actualizaremos en su momento para que, al calcular el modelo en cuestión, esta se tenga en cuenta.

  

  

  

Generación del modelo. Cálculo.

  

 * NOTA : Debido a las actualizaciones y modificaciones que incorpora la AEAT en las definiciones de los modelos fiscales, de forma regular se van añadiendo nuevas definiciones de los modelos en AHORA ERP y por ello como última definición del modelo del ejemplo es susceptible a futuros cambios.

 *

Para generar el modelo fiscal, seguiremos los pasos indicados en el documento [ _ERP - Obtención de los modelos fiscales_](ERP%20-%20Obtención%20de%20los%20modelos%20fiscales.md) , seleccionando el  _Modelo 111_ y procediendo como se indica en dicho documento para obtener este modelo.

![](../../../docs_assets/images/x8CHh0FbBrx8pFxGO2qvrs8njC0WFeOUKQ.png)  

Una vez generado el modelo, desde el menú  _Modelo_ (1), procederemos al cálculo de los datos a incluir en el mismo mediante la opción  _Calcular_ (2) de dicho menú. Obteniendo el modelo calculado, en el que podemos ver en la pestaña registros (1) las facturas generadas con la retención  _Servicios profesionales_ (2) y el total a ingresar por retenciones (3).

  

![](../../../docs_assets/images/3u0-08U01u2PzppDA02shXWiIVVvc96lug.png)  

Una vez validados los datos de la pestaña  _Registros_ , podemos pasar a la pestaña  _Totales_ (4), para informar de cualquier otro tipo de retenciones, tal y como podemos ver en las siguientes imágenes.

  

![](../../../docs_assets/images/VYlB_4aOGAy2I3CGWT9KXhuEtsQkEHP2EQ.png)![](../../../docs_assets/images/p57OQSAw5HsHU2eXO1Ep3gqTzkIyEYGbJA.png)

![](../../../docs_assets/images/mCdOWhkHZYEFLqyjY1YfJwiOhNgTsRhR2g.png)

  

  

  

Generación del modelo. Validación.

Una vez informadas todas las retenciones, en la pestaña  _Totales_ , y validadas las mismas, desde el menú  _Modelo_ (1), pasaremos a validar el mismo mediante la opción  _Validar_ (2), para poder generar el fichero telemático que enviaremos a la Agencia Tributaria desde su página web.

![](../../../docs_assets/images/MIzPB5JcYHU3r-B7E3vXXJbhVNuPQGeoXA.png)

  

Generación del modelo. Documento telemático.

Una vez validado el modelo, podemos proceder a la generación del fichero telemático, con el fin de entregarlo a la AEAT. Para ello, accederemos al menú  _Documento_ (1) y a la opción  _Generar_ (2).

![](../../../docs_assets/images/TloU9IN26LQrhHUdA6CPzc4tn9c6q5mf4g.png)  

Una vez generado el fichero, tendremos la opción de visualizarlo en el momento o no, respondiendo en la siguiente ventana.

![](../../../docs_assets/images/gdvOAR04-JBibPOsZhefsjIspN5i3QItqw.png)  

En caso de haber respondido que no queremos visualizarlo, en cualquier momento podemos visualizar dicho fichero, incluso editarlo, volviendo al menú  _Documento_ (1), mediante la opción de menú  _Editar_ (3).

Si debido a cualquier motivo, como la actualización de una nueva factura, necesitamos volver a generar el fichero. Habría que eliminar el mismo, mediante la opción  _Eliminar_ (4) de este menú.

  

Generación del modelo. Presentación.

Una vez validado y presentado el modelo en la AEAT, para evitar la eliminación o modificación accidental del mismo, desde el menú  _Modelo_ (1), utilizaremos la opción  _Presentar_ (2) para bloquearlo.

![](../../../docs_assets/images/00-YhNZlZgmPyVEog7eM5F1DVKTKtfVTIA.png)  

  

Recálculo del modelo

En el caso de querer recalcular un modelo, que todavía no haya sido presentado pero que ya esté validado, habiendo ya generado el fichero telemático, tendremos que repetir los pasos seguidos hasta la generación del fichero, pero de forma inversa.

  
Desde el menú  _Documento_ (1), procederemos a eliminar el fichero telemático, mediante la opción de menú  _Eliminar_ (4).

![](../../../docs_assets/images/LddsAIXPT3BQSd3JXKKmHkWcu-Y43E8YfQ.png)

  

Desde el menú  _Modelo_ (1), con la opción de menú  _Deshacer validación_ (2) procederemos a eliminar la validación del modelo y así activaremos la opción  _Deshacer cálculo_ (3). Utilizando esta última opción, dejaremos el modelo en un estado tal que nos permita volver a calcularlo, incluyendo las facturas actualizadas desde el último cálculo (*).

![](../../../docs_assets/images/kmTfRwDP77Kg-_bgjyBDGx9npEjG71WOpA.png)  

(*) Esta opción eliminará todos los datos introducidos en la pestaña  _Totales_ , teniendo que volver a introducirlos manualmente.