# TPV - Entorno - Lista de Tickets

En la versión 4.4.2400.100 se modifica la forma de obtener y visualizar los tickets pendientes, tanto en el entorno clásico como en el entorno táctil.

  

Hasta este hotfix, esta lista se obtenía de dos procedimientos almacenados que se podían personalizar para modificar los datos visualizados en los selectores de tickets:

  * pTPV_Inicializar : carga inicial del entorno de TPV, incluida la lista de tickets pendientes.
  * ptpv_refrescar_APP : proceso que se llama cada vez que se requeire cargar la caja o un ticket en concreto, por ejemplo, cuando se crea un nuevo ticket.

Ambos procedimientos, como se ha comentado, tienen sus propios personalizados que se pueden modificar para cambiar la nomenclatura estándar de visualización de Tickets, de Ticket Nº X a, por ejemplo, el nombre del cliente o del contacto asociado al Ticket.

  

![](../../docs_assets/images/R64FuOobI97xKy-p8wjOIYJPq9zReps7VQ.png)

  

No obstante, puesto que son procedimientos que trabajan con consultas XML anidadas, la modificación podía llegar a ser algo compleja.

  

En la versión 4.4.2400.100 , se incluye un origen de datos AHOR132 , que es el nuevo origen de estos tickets, de forma que la personalización pasa por modificar la vista asociada a este origen de datos, resultando más sencillo de tratar y de personalizar.

 * Importante : Si se tiene una personalización previa de los procedimientos almacenados comentados, esta personalización se tendrá que llevar al nuevo origen de datos. De no hacerlo, la lista de tickets se visualizará con la nomenclatura estándar.

 *