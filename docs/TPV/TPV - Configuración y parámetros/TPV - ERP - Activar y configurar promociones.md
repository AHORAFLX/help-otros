# TPV - ERP - Activar y configurar promociones

Para trabajar con promociones en AHORA TPV se requiere activar el parámetro GESTION_PROMOCIONES el cual en estado activo ejecuta los procesos relativos al calculo de promociones en pedidos y TPV.

  

Además de este parámetro, existen dos opciones mas de configuración dependientes de parametría, estas opciones son:

  * ARTICULO_PROMOCION_REGALO -> Indica el artículo para descuento que se aplicara a las promociones de regalo. El articulo ha de ser no inventariable.
  * DESCUENTO_PROMOCION ->Indica en que descuento de la línea de Pedido donde se guarda el descuento de la Promoción. Si el valor está en DtoLP1, el valor de la promoción sustituye al descuento indicado en la lista de precios en este campo, se recomienda revisar este parámetro para indicar correctamente sobre que campo va a aplica la promoción cuando sea de tipo descuento.

  

Una vez activado el parámetro es necesario acceder al objeto promociones desde AHORA ERP para poder añadir todos los artículos a la promoción, así como asignar el o los clientes a la promoción que se desea utilizar en AHORA TPV.![](../../docs_assets/images/JaHaGZZXfrVf4-VVT8HaMcqa6NWWbVwhAw.png)  

  

Para saber mas acerca de como funcionan las promociones en AHORA ERP se puede consultar el siguiente artículoGestión de Promociones.