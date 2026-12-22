# TPV Offline - Limitaciones

Con el fin de minimizar el impacto de mantener datos replicados en varias bases de datos, se ha optado por establecer ciertas limitaciones que podrían desparecer en futuras versiones de AHORA TPV Offline.

  

  * El entorno offline, tal y como se ha comentado en apartados anteriores, está pensado para comunicar delegaciones (tiendas) distantes con una Central. En el caso de querer usarlo para diferenciar cada caja de una misma tienda, es importante tener en cuenta que cada una de esas instalaciones deberá tener su propia base de datos, con su propia delegación y su propia numeración de documentos. De la misma forma, cuando se aplique un hotfix a central se deberá aplicar a todas las cajas configuradas de esta forma. El offline sólo garantiza el intercambio y sincronización de datos, nunca de estructura (tablas, procedimientos, vistas, etc)

  * Una base de datos Offline no debe ser accesible ni manipulable por el ERP. Estas bases de datos sirven sólo como copia ligera del entorno offline, permitiendo la creación de tickets, movimientos, aperturas y cierres como paso previo a la comunicación con la base de datos central. Cualquier modificación sobre la misma sólo debe hacerse por los propios procesos del offline y de la TPV.

  

  * Cuando una caja se defina como offline desde el mantenimiento de cajas del ERP, nunca se debería cambiar a online. De hacerlo, la TPV de la tienda trabajaría directamente sobre la base de datos central, generando las aperturas, tickets, documentos y cierres de caja en la misma. Esto generaría conflictos en las numeraciones de los datos entre central y tienda, además de dejar desactualizados los datos de la tienda.

  

  * La creación de documentos (pedido/albarán/factura) sólo se puede llevar a cabo en la Tienda para la serie de la tienda (delegación). Puesto que no se puede garantizar que se respete la numeración si se crean en dos bases de datos a la vez, los documentos se crearán en la Tienda al cobrar los tickets y se enviarán a central con un mensaje. Es importante que no se trabaje, bajo ningún concepto, con las series de las delegaciones de tienda en una base de datos que no sea la propia de la tienda. El proceso de activación del catálogo Central creará una serie de triggers para evitar que se creen pedidos, albaranes y facturas sobre una serie que esté incluida como serie de una caja definida como offline.

  

  * En una caja definida como offline la mayoría de procesos serán online (trabajo directo sobre la base de datos central), excepto los procesos sobre los que se garantiza la venta. Estos procesos (apertura de caja, cobro de tickets, movimientos de entrada y salida de la caja y cierres de caja) se lanzarán siempre en la base de datos de la tienda, sincronizándose con Central siempre que exista conexión directa con su API.

  

  * En caja offline sólo se podrá trabajar con pedidos no cobrados (ticket y pedidos pendientes). En el momento en el que se cobren (tienen albarán) se recuperarán siempre online. Los cambios no se propagarán en ningún momento a la tienda, con lo cual tendremos documentos no coincidentes entre central y tienda. Sin embargo, puesto que sólo nos interesa garantizar la venta, una vez cobrados no es relevante el estado en el que se encuentren en la tienda.

  * Siguiendo con el punto anterior, no es posible compartir pedidos pendientes entre tiendas o desde central. No es posible recuperar y cobrar un pedido de otra tienda puesto que la funcionalidad de pedido (hasta el cobro del mismo) es offline y, por tanto, sólo se consultarán los pedidos en la API Offline (base de datos de la tienda), no existiendo estos pedidos de otras bases de datos.

  

  * En una caja offline no se puede asignar anticipos ni vales regalo. Puesto que el identificador del anticipo es el código que se da al cliente, no se puede garantizar que el anticipo creado en offline no coincida con otro anticipo con el mismo id creado en online o en otra tienda.

  

  * No se deberá crear, bajo ningún concepto, una apertura, cierre, o movimiento de caja desde el ERP en la base de datos central para una TPV de tienda. Estos datos no se sincronizarán con la tienda, existiendo el riesgo de encontrarse aperturas, movimientos y cierres duplicados que será necesario solucionar manualmente antes de seguir con el proceso de comunicación.

  

  * Desde el momento que existe una caja definida como offline trabajando sobre una base de datos (delegación) no se debe crear ninguna otra caja de tipo online. De hacerlo, una caja creará documentos en la base de datos central, para la delegación de la caja, mientras la offline creará documentos en la base de datos de la tienda para la misma delegación.