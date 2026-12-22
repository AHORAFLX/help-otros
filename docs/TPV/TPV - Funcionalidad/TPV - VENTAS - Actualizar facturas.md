# TPV - VENTAS - Actualizar facturas

Desde la versión 4.4.2400.8 es posible actualizar las facturas de venta de forma automática, tan solo es necesario activar el parámetro TPV_ACTUALIZAR_FACTURAS , consulta el siguiente artículo para ver cómo.

 * IMPORTANTE:

El parámetro modifica el cobro de AHORA TPV Techfun y se ha probado exclusivamente en esta TPV. Los procedimientos modificados son estándar, sin embargo, si existe algún procedimiento adicional que genere facturas en la TPV Clásica y no se utilice desde TPV Techfun, al no modificarse no actualizará las facturas al utilizarse en la TPV Clásica.

Es decir, si se activa el parámetro se garantiza el correcto funcionamiento en TPV Techfun y el "posible" funcionamiento correcto en la TPV Clásica (descontinuada) al menos en cobros de venta directa y cierres de caja. Se desaconseja usarlo en la TPV Clásica.

 *

El cobro del ticket es atómico, si la factura no se puede actualizar no se podrá cobrar. O se arregla el error antes del cobro, o se deshabilita el parámetro y se vuelve a trabajar sin actualización automática.

Actualizar la factura puede suponer un retardo adicional (y apreciable) al tiempo de cobro habitual.

Deja de tener sentido determinados procesos que no se pueden hacer sobre pedidos con facturas actualizadas como, por ejemplo, "Cambiar Forma de Pago". El botón seguirá activo, pero a la hora de hacer el cambio dará un error controlado tal cual lo está haciendo ahora.

El cierre de caja también está transaccionado. Si está activo el parámetro y una de las facturas no puede actualizarse, el cierre no se llevará a cabo.

  

Cuando se trabaja con el parámetro TPV_GENERARALBARANAUTO a ON, al realizar el cierre de caja se generan las facturas y se actualizan, en caso de no querer que estas se actualicen, es necesario tener el parámetro TPV_ACTUALIZAR_FACTURAS a OFF.