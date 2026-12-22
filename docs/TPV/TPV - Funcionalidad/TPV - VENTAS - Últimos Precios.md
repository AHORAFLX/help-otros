# TPV - VENTAS - Últimos Precios

En la versión 5.0.0.52 se incluye una nueva funcionalidad en la línea del ticket que permite consultar el histórico de los precios de venta del artículo para el cliente del ticket.

  

![](../../docs_assets/images/DgoShY3y-ZtOHagubdB6K5SnpG8lG3VyxQ.png)

  

Esta nueva opción sobre la línea del ticket seleccionada, muestra un buscador con todos los pedidos de ese cliente que contengan ese artículo, sin discriminar por tipo de pedido o estado del mismo. Esto es, mostrará los pedidos tanto si son del ERP como de la TPV, y los pedidos pendientes, finalizados o abonado.

  

![](../../docs_assets/images/ArgfFwFKbqvfEJ9r0QRisCMIXeOBk9jUfw.png)

  

La información contenido en este buscador es la información exacta del momento de inserción de la línea, tanto si la TPV está configurada para trabajar a PVP como si no lo está. Es decir, es el importe que se debería introducir en la ventana de inserción y edición de la línea del ticket para llegar al precio final (con IVA, tras aplicar los descuentos, etc) que realmente pagó el cliente en la venta original.

  
![](../../docs_assets/images/A1KdBl70Lq-1lc_MhhFoNRmlx78QaiUZ6Q.png)

  

Por defecto se muestra la misma información que se puede consultar con la opción "Ver Últimos Precios" de la línea del pedido en el ERP, exceptuando que en la TPV también se muestra la cantidad de la línea.

  

![](../../docs_assets/images/xBep8u61VmOo-Do_KemBw6BAwYS7BlD6MQ.png)

  

Cualquier cambio que se requiera sobre la configuración estándar (añadir o quitar columnas) tendrá que ser acometida utilizando el Personalizador de la TPV, modificando el buscador y su origen de datos.

  

![](../../docs_assets/images/jcNTwhKZQIZXsGsSVXTqPU8ORxoQnOcS2A.png)