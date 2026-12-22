# TPV Offline - Configuración mínima en ERP

Al igual que para trabajar con AHORA TPV para trabajar en modo Offline es necesario disponer de una configuración mínima (teniendo en cuenta las limitaciones).

  

NOTA:

Si no dispones de la TPV configurada, para configurar la misma se puede utilizar el asistente Tienda Core , o ejecutar el proceso por base de datos de forma manual. Consulta el [siguiente artículo](../../../TPV/TPV%20-%20Configuración%20y%20parámetros/TPV%20-%20Configuración%20y%20Parámetros%20TIENDA%20CORE.md) para ver como realizarlo.

Con el modo Offline además hay que tener en cuenta lo siguiente:

  * Será necesario dar de alta 1 delegación por cada tienda que se vaya a crear. Se da de alta la delegación y se indica en la propia ficha de la caja. El proceso de dar de alta las delegaciones se realizará desde central y después se sincronizará, manteniendo las bases de datos de las delegaciones (tiendas) vacías.
  * Cada delegación debe tener sus propias series de facturación.
  * El almacén debe tener indicada la delegación correcta.
  * No realizar nunca una apertura o cierre desde el ERP en Central. Todo se realiza desde TPV.
  * Revisar periódicamente los mensajes en el centro de comunicaciones.

¡Ante la duda, consúltanos!