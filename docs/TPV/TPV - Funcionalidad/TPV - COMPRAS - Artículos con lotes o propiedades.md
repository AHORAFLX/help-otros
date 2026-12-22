# TPV - COMPRAS - Artículos con lotes o propiedades

En AHORA TPV es posible realizar compras a nuestros proveedores de artículos para así aprovisionar el almacén de forma rápida sin necesidad de utilizar AHORA ERP.

  

En este artículo se va a explicar la compra de un artículo que gestiona lotes y de un artículo que gestiona propiedades.

 *

_NOTA: Si quieres averiguar como es el proceso de compra en AHORA TPV, consulta este artículo _[ _TPV - MENÚ COMPRAS - Operativa de compras_](TPV%20-%20MENÚ%20COMPRAS%20-%20Operativa%20de%20compras.md)

Para comenzar a realizar compras, es necesario tener activada esta funcionalidad, puedes consultar el siguiente artículo para ampliar información [TPV - Parámetros - Activación de Compras y Logística](../TPV%20-%20Configuración%20y%20parámetros/TPV%20-%20Parámetros%20-%20Activación%20de%20Compras%20y%20Logística.md).

 *

En primer lugar se debe generar un pedido de proveedor desde el menú de la aplicación Compras - Generar pedido de proveedor.

  

![](../../docs_assets/images/uMF4xAOdyB_nDQCrvpqXAzMkaJGg7r3Vmw.png)

  

Se activa el buscador de proveedores y se selecciona el proveedor al que realizar el pedido. 

  

![](../../docs_assets/images/28H3cFHtSiketEdtvyxYb7d0ML2Ml1Nd7w.png)  

En la sección principal, aparece un nuevo ticket de compra, en la cabecera ya se encuentra establecido el proveedor indicado y una botonera con las acciones disponibles.

  

![](../../docs_assets/images/oPFgj32sZo8Qsg6q0LbxK5vNA7wcRLRdcg.png)  

Se busca el artículo por cualquiera de los campos disponibles (Código de barras, descripción, IdArticulo o desde el buscador) y se indica la cantidad.

  

![](../../docs_assets/images/y-tvF2MVj5vPcmrT4WWo1DSjKAl25877dA.png)

  

Y se inserta en la línea, destacamos que el campo cantidad está bloqueado en la compra de lotes, por lo que hay indicar la cantidad en el paso anterior. En el resto de artículos está habilitado.

  

![](../../docs_assets/images/PqVm9xlIyAQaTWuYW-G_tB-CjZWejoCbNw.png)  

Al tratarse de una compra rápida, los precios de compra del artículo no son visibles.

 * NOTA:

 _Desde la versión 4.4.2200.39 se incluye la posibilidad de mostrar u ocultar los totales del ticket utilizando el parámetro TPV_VER_PRECIOS_COMPRAS. El valor a ON mostrará los subtotales, totales e IVA utilizando los valores de las listas de precios de los proveedores. El valor a OFF mostrará siempre 0._

 *

Una vez insertados todos los artículos que se van a comprar a este proveedor, el siguiente paso es guardar el pedido del mismo. Esto se puede realizar directamente desde el botón guardar de la cabecera del pedido.

  

![](../../docs_assets/images/BOJnz00_ZMh4YjAl3bafFxSVkmCn0xP7yQ.png)

  

O desde el menú de la aplicación COMPRAS - Guardar pedido.

  

![](../../docs_assets/images/_16Ocpb02w3HvnO-WHuHx1ng6wwnqHEwgQ.png)  

 * _NOTA:__No es posible comprar artículos con lotes y números de serie en el mismo pedido._

 *

A continuación se debe recibir el pedido (1) o recuperarlo (2) si ya no lo tenemos en pantalla y posteriormente recibirlo cuando ya tenemos el albarán del proveedor.

  

![](../../docs_assets/images/unzj02dIAxNuA8K6IyM8unCs90vHAbbyzA.png)

  

Al recibir el pedido se abre la pantalla de recepción, donde se indica el nº de lote del proveedor. En caso de tener un lote diferente para cada unidad del articulo, es necesario dirigirse al ERP e indicarlo a través del detalle de movimientos.

  

![](../../docs_assets/images/rqJQPSlB-0HsxfcC4CKZDPM0OvEEDxQCmw.png)

  

Pedido de proveedor con artículo que gestiones propiedades

  

Para este tipo de artículo, el proceso de la compra se realiza de la misma forma que con un artículo normal o con lotes, salvo que se pueden indicar las propiedades que se compran si el artículo las tiene definidas. Únicamente cambia la ventana de inserción del artículo que se muestra de la siguiente manera.

  

![](../../docs_assets/images/6aNHninWGKsETLyV8bHQnq5va7tCs2dCug.png)