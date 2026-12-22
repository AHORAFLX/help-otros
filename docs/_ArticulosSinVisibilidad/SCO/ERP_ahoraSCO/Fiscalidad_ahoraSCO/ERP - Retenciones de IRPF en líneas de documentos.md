# ERP - Retenciones de IRPF en líneas de documentos

Introducción

  

El objetivo del presente artículo es detallar de forma clara a través de capturas de ejemplos cómo trabajar con las retenciones por línea para aclarar cual es su funcionamiento y evitar cualquier duda en su uso para versión 4.4.2200 o posterior.

  

  

  

Mantenimiento Retenciones

  

<table class="fr-no-borders" style='box-sizing: border-box; border-collapse: collapse; border-spacing: 0px; background-color: rgb(255, 255, 255); max-width: 100%; border: none; empty-cells: show; cursor: default; color: rgb(24, 50, 71); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 750px;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043061614835" src="../../../../docs_assets/images/AQBJYYhAC11H6awG9o7T8vV0idkW1-UXoA.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box; font-style: italic;">Acceder al mantenimiento de las retenciones</em></span></div></td></tr></tbody></table>

 

  

Siguiendo los pasos indicados en la captura de pantalla, podemos configurar las retenciones que necesitamos modificar/añadir para luego trabajar con los mismos.

  

 * NOTA: El usuario debe ser consciente de los cambios/modificaciones que realice, puesto que son datos que se van a trasladar en los documentos cuando los utilice.

 * Nuevo Proveedor con retención asociada

  

Al crear un nuevo Proveedor, podemos asignar retenciones tanto por línea como por cabecera que se trasladará a los documentos de compra.

  

<table class="fr-no-borders" style='box-sizing: border-box; border-collapse: collapse; border-spacing: 0px; background-color: rgb(255, 255, 255); max-width: 100%; border: none; empty-cells: show; cursor: default; color: rgb(24, 50, 71); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 750px;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043061626104" src="../../../../docs_assets/images/oTapC09XcxUIHZXETznXkQjzKPl_wcUVaQ.png" style='box-sizing: border-box; border: 0px; vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; cursor: pointer; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: center; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 339px;'/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box; font-style: italic;">Asociar retenciones en la ficha de proveedor</em></span></div></td></tr></tbody></table>

 

  

  

En el pedido de compra veremos que por defecto se hereda la retención indicada en la ficha del proveedor "Ret. Lín.", aunque podremos cambiarla si fuera necesario:

  

<table class="fr-no-borders" style='box-sizing: border-box; border-collapse: collapse; border-spacing: 0px; background-color: rgb(255, 255, 255); max-width: 100%; border: none; empty-cells: show; cursor: default; color: rgb(24, 50, 71); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 750px;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043061620135" src="../../../../docs_assets/images/0n2vWYjll1eEydxIa0VKp2uRifdvZ274Fw.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: 606px;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box; font-style: italic;">Retención en nuevo pedido indicada en la ficha del proveedor</em></span></div></td></tr></tbody></table>

 

  

  

  

Cuando generaremos el albarán, este tendrá asignada la retención indicada en las líneas de pedido. Al generar la factura, si en la ficha de proveedor, hemos informado de "Ret. Cab." se calculará también la retención además de las retenciones por línea.

  

<table class="fr-no-borders" style='box-sizing: border-box; border-collapse: collapse; border-spacing: 0px; background-color: rgb(255, 255, 255); max-width: 100%; border: none; empty-cells: show; cursor: default; color: rgb(24, 50, 71); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 750px;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043061622743" src="../../../../docs_assets/images/vJhRNyolr5wlAeNVmIzsgbavibYy7XQCpg.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: 584px;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box; font-style: italic;">Retenciones en la factura</em></span></div></td></tr></tbody></table>

 

  

  

Al actualizar la factura podremos comprobar que las retenciones, el IVA, y los apuntes contables de la operación son los correctos y podremos comprobarlos en:

  

  * Retenciones: Inicio - Gestión - Contable - Resumen retenciones (sólo se muestran las retenciones de IRPF).
  * IVA: Factura - Ver - Libro de IVA
  * Apuntes contables: Factura - Ver - Apuntes

  

  

  

Nuevo Proveedor con retención asociada y moneda distinta a €

  

Con la nueva funcionalidad implementada, podemos gestionar retenciones por linea en los documentos de compra con moneda distinta a €. 

  

Tenemos que recordar que, aunque en los documentos trabajemos con moneda extranjera, los registros en el Libro de IVA y la contabilidad se mostrará con importes en €.

  

  

  

  

Serie de Facturación clientes con retención asociada por línea

  

Para trabajar con las retenciones por línea en los documentos de venta, una vez configuradas las retenciones su la tabla de mantenimientos que se ha mencionado en los el punto anterior, tenemos que informar de las retenciones en las series de facturación que heredarán las líneas de los documentos por defecto en nuestras ventas.

  

  

  

<table class="fr-no-borders" style='box-sizing: border-box; border-collapse: collapse; border-spacing: 0px; background-color: rgb(255, 255, 255); max-width: 100%; border: none; empty-cells: show; cursor: default; color: rgb(24, 50, 71); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 750px;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043061631289" src="../../../../docs_assets/images/wUhrcw8F2mPQz224RqB7EYvDTh1AJYAlcQ.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box; font-style: italic;"><span style="box-sizing: border-box; font-size: 11px;">Informar la retención en la serie de facturación</span></em></span></div></td></tr></tbody></table>

 

  

  

Al crear un pedido de cliente con la serie que tiene informada la retención asociada, podremos comprobar que las líneas heredan la retención de la serie, aunque se puede cambiar la retención si fuera necesario.

Los siguientes documentos, albarán y factura reflejarán la retención indicada en el pedido. 

  

En la factura generada, también podemos indicar el % de retención de garantía en la cabecera de la factura, igual que también podremos cambiar la retención asignada en la línea de la factura.

  

Al actualizar la factura podremos comprobar que las retenciones, el IVA, y los apuntes contables de la operación son los correctos y podremos comprobarlos en:

  

  * Retenciones: Inicio - Gestión - Contable - Resumen retenciones.
  * IVA: Factura - Ver - Libro de IVA
  * Apuntes contables: Factura - Ver - Apuntes

  

  

Serie de Facturación clientes con retención asociada por línea y moneda distinta a €

  

Igual que en los documentos de compra, podemos gestionar retenciones por linea en los documentos de compra con moneda distinta a €, siempre y cuando en la ficha del cliente se informe de la moneda distinta a €.

  

Tenemos que recordar que, aunque en los documentos trabajemos con moneda extranjera, los registros en el Libro de IVA y la contabilidad se mostrará con importes en €.

  

  

  

  

Contratos de cuotas con retenciones por línea

  

Al crear nuevo contrato de cuotas ahora podemos insertar líneas con retención y otras sin retención. Una vez que facturemos una cuota del mismo, podremos comprobar que la retención informada se hereda. La retención se reflejará correctamente en los siguientes documentos como el pedido y factura. 

  

Al actualizar la factura podremos comprobar que las retenciones, el IVA, y los apuntes contables de la operación son los correctos y podremos comprobarlos en:

  

  * Retenciones: Inicio - Gestión - Contable - Resumen retenciones.
  * IVA: Factura - Ver - Libro de IVA
  * Apuntes contables: Factura - Ver - Apuntes

  

  

Referencia catastral

  

Ya es posible, cuando la retención en la línea de factura es de tipo Alquiler, asociar una referencia catastral a dicha línea en las facturas de cliente/deudor y proveedor, utilizando la misma funcionalidad que hemos utilizado hasta ahora en las facturas de acreedor.

  

Con el botón derecho, sobre la línea que tiene configurada una retención de alquiler, tenemos acceso a las opciones de menú que nos permiten Asociar, Visualizar y Eliminar la referencia catastral en dicha línea de factura.

  

![](../../../../docs_assets/images/CjPQ3Uiu3a2B0sL5pRaau8dHR38TU4v9Dg.png)  

  

En el caso de los contratos de cuotas, la referencia catastral se indicará en la propia línea del contrato y desde allí se llevará a la factura de cliente generada por este contrato.

  

![](../../../../docs_assets/images/l_sAMZiwlagsdfxwjwUQW-v6YjAyrvRA3A.png)