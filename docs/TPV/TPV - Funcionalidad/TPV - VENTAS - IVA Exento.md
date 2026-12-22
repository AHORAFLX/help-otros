# TPV - VENTAS - IVA Exento

Desde la versión 5.0.0.60 , con motivo del despliegue de la gestión de certificaciones (TBAI, VERIFACTU...) en Ahora ERP , se incluye una serie de funcionalidades adicionales en Ahora TPV que permiten el correcto funcionamiento de los procesos de venta antes circuitos tales como la gestión de líneas con IVA Exento.

  

En los entornos configurados con algún tipo de certificación, tal y como sucede con el TBAI , es obligatorio incluir el motivo de exención cuando se trabaja con líneas de ticket con IVA Exento (entre otros supuestos) como paso obligatorio y previo a la subida de la factura generada y actualizada a la correspondiente hacienda foral o agencia estatal.

  

Para evitar errores de pre-validación se han llevado a cabo varias acciones:

  * La creación de la línea con un motivo de exención por defecto para evitar al empleado tener que seleccionar e informar de este motivo de exención.
  * La creación de un nuevo botón en la línea para poder modificar este motivo de exención.

  

![](../../docs_assets/images/SBzShrPLN9TtPuHz4OE2gjg_J6BB-E1Tsg.png)

  

Este nuevo botón sólo aparecerá si se cumplen las siguientes condiciones:

  * Se ha configurada una certificación en la empresa desde Ahora ERP.
  * Es un ticket de Venta no cobrado.
  * La línea no está anulada.
  * La línea ya tiene informado un motivo de exención.

  

Estos datos se propagarán al pedido/albarán/factura, dando errores controlados de prevalidación de la certificación en caso de no estar correctamente informados.