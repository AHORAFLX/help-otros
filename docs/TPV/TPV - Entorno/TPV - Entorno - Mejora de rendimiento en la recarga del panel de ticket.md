# TPV - Entorno - Mejora de rendimiento en la recarga del panel de ticket.

Desde la versión 4.4.2400.96 se implementa una mejora de rendimiento en la carga del tickets que se visualiza en pantalla. Se permite la reutilización de los datos globales del Ticket actual en los datos que carga en pantalla el componente de visualización del mismo, esto permite que la actualización visual del tickets se haga en menos tiempo al prescindir de una actualización que en la mayoría de los casos es recurrente al obtener los mismos datos, en la obtención de los datos globales del ticket de trabajo y los datos que mostramos en el desglose del tickets que se muestra en pantalla. 

  

Para utilizar esta opción es necesario personalizar los modelos de desglose del ticket de venta borrándoles el origen de datos que tienen seleccionado. Cuando el modelo que se monta en el componente del desglose de tickets no tenga origen de datos seleccionado cargará los datos del ticket global.

  

Los modelos afectados son táctil (AHOR8) y clásico (AHOR7) "Desglose de ticket venta".

  

  

![](../../docs_assets/images/vunf5ntPO8QHOpZzMawwoDIy26007OZUGA.png)

  

Hay que ter en cuenta que en el momento en el que se personalicen los modelos mencionados estos ya no recibirán actualizaciones desde fabrica al estar personalizados y cualquier actualización del modelos entandar se tendrá que traspasar de forma manual al personalizado