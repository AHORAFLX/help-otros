# ERP - Facturas rectificativas sin factura de venta a rectificar

En la versión actual de AHORA ERP, es posible realizar una factura rectificativa sin tener la factura a rectificar en el sistema. Tanto de venta como de compra.

  

<table style="box-sizing: border-box; max-width: 100%; border-collapse: collapse; border-spacing: 0px; cursor: default; border: none; width: 656.875px;"><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; cursor: text; font-size: 13px; padding: 4px; border: 1px solid rgb(175, 175, 175); width: 655.875px;"><p style="box-sizing: border-box; margin-bottom: 0px; margin-left: 0px; font-size: 13px; line-height: 18px; word-break: normal; overflow-wrap: break-word; padding-top: 4px; color: rgb(24, 50, 71); text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif; font-size: 13px;"><strong style="box-sizing: border-box; font-weight: bold;">Este mismo proceso sería válido para una factura de compra sería el mismo, solo que a partir de una factura de acreedor.</strong></span></p></td></tr></tbody></table>

 

  

Para ello, en el caso de una factura de venta, crearemos una nueva factura de deudor, asignando únicamente el cliente y guardándola.

  

[![](../../../../docs_assets/images/7twif7YmSAgg_BmMHQXpj-CGVeJuDf6HRQ.png)](http://mi.ahora.es:8111/viewType.html?buildTypeId=Erp_Erprelease01&branch_Erp=14363-ampliar-el-numero-de-digitos-de-subcuentas&tab=buildTypeStatusDiv)

_Fig 1. Factura de acreedor_

  

A continuación, desde el menú Factura asignaremos las facturas a rectificar desde esta factura de deudor.

  

![](../../../../docs_assets/images/4nBXYZM3V0IjSbgRVYiRIFbisvYgoOYWwQ.png)

_Fig 2. Apertura de rectificación de facturas_

  

Como podemos ver, si existe alguna factura rectificable aparecerá en esta ventana. Para rectificar esta factura solo tendríamos que activar el check de su izquierda y Aceptar. Y para asignar facturas que no existen podremos escribir directamente en un nuevo registro de la rejilla.

  

![](../../../../docs_assets/images/eipo0N7BYkaiVkTn4qABx-SjXcQ0lL1pag.png)

_Fig 3. Selección de facturas a rectificar_

  

En un nuevo registro, indicaremos el número de factura que queremos rectificar y que se supone que tenemos en papel, la fecha de dicha factura y su importe. Como podemos ver, el check se activa automáticamente.

  

Solo nos queda Aceptar y rellenar la factura de deudor como haríamos con cualquier otra rectificativa.