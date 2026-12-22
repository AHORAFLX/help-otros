# TPV - ERP - Actualizar facturas

Desde la versión 4.4.2400.8 , es posible activar el parámetro TPV_ACTUALIZAR_FACTURAS.

Los parámetros se activan a través del menú de la aplicación AHORA ERP → Configuración → Parámetros de la aplicación o a través de la base de datos SQL.

![](../../docs_assets/images/r7zY92QirplTnKXb_pMlIR0l1auIJgTYFQ.png)

  

  

Para activar este parámetro también se puede realizar desde el configurador de TPV de Tienda core.

![](../../docs_assets/images/507KJI8lDuW20UOJe7tne_crHXomlpKVUQ.png)

  

 * NOTA:

Si quieres ampliar información acerca de como utilizar el configurador Tienda core , consulta el [siguiente artículo](TPV%20-%20Configuración%20y%20Parámetros%20TIENDA%20CORE.md).

  

IMPORTANTE:

El parámetro modifica el cobro de la TPV Techfun y se ha probado exclusivamente en AHORA TPV. Los procedimientos modificados son estándar, sin embargo, si existe algún procedimiento adicional que genere facturas en la TPV Clásica y no se utilice desde TPV Techfun, al no modificarse no actualizará las facturas al utilizarse en la TPV Clásica. 

 *

  

Es decir, si se activa el parámetro se garantiza el correcto funcionamiento en AHORA TPV Techfun y el "posible" funcionamiento correcto en la TPV Clásica (descontinuada) al menos en cobros de venta directa y cierres de caja. Se desaconseja usarlo en la TPV Clásica.