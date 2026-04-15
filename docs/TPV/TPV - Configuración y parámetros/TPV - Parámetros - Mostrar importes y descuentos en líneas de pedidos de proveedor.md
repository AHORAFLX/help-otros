# TPV - Parámetros - Mostrar importes y descuentos en líneas de pedidos de proveedor

La aplicación AHORA TPV permite establecer la visualización de los totales de un ticket recuperado a partir de un pedido de proveedor desde el apartado de "Compras "

  

![](../../docs_assets/images/JPIgBOEsaDrCQr4TgaVGg4Y0Rxbd0ujmow.png)

  

Habitualmente los pedidos a proveedor no suelen contemplar ni precios ni descuentos, sin embargo, si los proveedores tienen definidas listas de precios para los artículos gestionados por la TPV, existe la posibilidad de establecer el parámetro TPV_VER_PRECIOS_COMPRAS a ON para mostrar los totales en el Ticket.

  

![](../../docs_assets/images/XWy4hZzfT_nWJ_GCo4fGd7TVhAhmaLoF0g.png)

Este parámetro, no obstante, no afecta a la inserción de las líneas del ticket. Es decir, al añadir un artículo al pedido de compra ni se visualiza ni se permite editar el precio o el descuento del mismo.

  

![](../../docs_assets/images/zMVFociLTNDyprxFY0jdEjuHNipQbUY0Lw.png)

  

Para activar este parámetro, seguiremos los mismos pasos que en artículos anteriores, accedemos a la configuración de parámetros desde elmenú de la aplicación → Administración → Parámetros de la aplicación. A continuación, buscaremos el parámetro arriba indicado y procederemos a activarlo marcando el campo de tipo check.