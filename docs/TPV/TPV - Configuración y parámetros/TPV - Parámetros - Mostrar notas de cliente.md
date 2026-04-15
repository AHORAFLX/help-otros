# TPV - Parámetros - Mostrar notas de cliente

Desde la versión 5.0.0.32 es posible mostrar las notas del cliente en la TPV, al modificar el cliente de un ticket.

  

Para poder mostrar las notas es necesario activar el parámetro TPV_MOSTRAR_NOTAS_CLIENTE.

  

Los parámetros se activan a través del menú de la aplicación AHORA ERP → Configuración → Parámetros de la aplicación o a través de la base de datos SQL.

  

![](../../docs_assets/images/uD5hPZa8OOd_1ZqW28GZVrD6djXpDzffNg.png)

  

Una vez activado el parámetro, y siempre que el cliente tenga notas incluidas desde el mantenimiento de clientes del ERP, se mostrarán en la TPV al cambiar de cliente un ticket.

  

![](../../docs_assets/images/0IWxWfJoJt1Al0f1ixXzrJadj6NOP33Fgw.png)

  

La única acción de la TPV que visualizará las notas, tal y como se ha comentado, es el cambio de cliente del ticket.

  

![](../../docs_assets/images/ksg3E2AK0reFc60ZdrSZq12v9YfwI8h8Rw.png)

  

  

Cualquier otra necesidad por parte del cliente (mostrarlas al cobrar, al guardar un pedido, al generar un albarán de crédito, al recuperar un pedido del ERP, etc) tendrá que ser personalizada (desde el personalizador de la TPV) utilizando el mismo esquema empleado en el proceso de cambio de cliente: aplicar el subproceso de mostrar las notas y modificar el origen de datos del proceso personalizado para que devuelva la condición necesaria para mostrar la ventana.

  

![](../../docs_assets/images/__7sTOM8HJCVoIHHQna1lWjiw5iJIQWmNA.png)