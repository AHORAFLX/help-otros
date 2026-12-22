# TPV Offline - Elementos del módulo de comunicación

El módulo de comunicación dispone de una serie de elementos visuales y acciones que facilitan tanto el proceso de despliegue como la posterior gestión del estado de la comunicación entre los nodos.

  

Estado de la conexión

Entre los nodos del módulo existe una relación bidireccional representada por una línea azul y un icono que, de una manera muy visual, muestra el estado de la conexión entre ambos nodos. Esta conexión especifica la conectividad de AHORA Servicio con la API destino.

El estado de la conexión, sin embargo, es unidireccional. Indicando el estado del nodo Central respecto al resto de nodos, nunca el estado de la conexión de las tiendas con el nodo Central.

El icono cambia tanto en forma como en color para indicar si hay conexión (1) o no hay conexión (2).

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 50.0000%;"><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043058155232" src="../../../../docs_assets/images/okH4hEoi9hdgFXeSgSTViZAT9u4JMd-8Hg.png" style="width: 349px;"/></td><td style="width: 50.0000%;"><span style="box-sizing: border-box; word-break: break-word; overflow-wrap: break-word; color: rgb(0, 0, 0); font-family: Calibri, sans-serif; font-weight: 400; text-align: left; text-indent: 0px; font-size: 13px;"><span style="box-sizing: border-box; word-break: break-word; overflow-wrap: break-word; font-family: Tahoma, Geneva, sans-serif;"><br/><img class="fr-fic fr-dii fr-bordered" data-attachment="[object Object]" data-id="2043058155266" src="../../../../docs_assets/images/4NfWw2fjl8sgh9OH3sdUDSyLpf0fSJke2g.png" style="box-sizing: border-box; border: 0px; max-width: 100%; cursor: pointer; text-align: left; width: 311px;"/></span><br/> </span><br/></td></tr></tbody></table>

 

  

Estado de los mensajes

  

Tanto en el proceso de despliegue inicial, como durante la sincronización habitual en un entorno comunicado, el paso de mensajes entre central y tienda se puede visualizar en tiempo real con los iconos situados en la parte superior de cada uno de los nodos.

![](../../../docs_assets/images/MdNCCivR2_gq6HscAdCRhnGPSJ0D5RRBMg.png)

  

Estos tres iconos unifican el estado de todos los mensajes del nodo, tanto los mensajes de entrada como los internos y los de salida. 

El icono del sobre azul muestra los mensajes pendientes de procesar.

El icono naranja con el signo de admiración muestra los mensajes que se están procesando (bloqueados).

![](../../../docs_assets/images/Re4A4FBy4qukLGRmIfyLlipTjBLkYU7_Lw.png)  

El tercer icono sólo aparece en aquellos nodos en los que se detecte un mensaje con error. 

![](../../../docs_assets/images/MpVGtGZNKm3Up2FEe8vW1heONzyJ6SJDTA.png)

Listados de mensajes

  

Desde el menú contextual de cada uno de los nodos se puede acceder al listado de los mensajes, tanto de entrada como internos o de salida.

![](../../../docs_assets/images/YO7dVGin-gt9g-46X4VqOrvcNUf-VQhVvA.png)

Desde el listado se puede visualizar la información relevante asociada al mensaje tal como su estado, las fechas de creación o proceso, el tipo de mensaje, el origen y destino del mismo, así como el error en caso de existir.

![](../../../docs_assets/images/DbmXENmM7hatvppt0JuV3rfPB7GqaBbQYw.png)

Es relevante, desde estos listados, la opción de poder finalizar o reenviar los mensajes que han dado error.

  * Finalizar mensaje: finalizar un mensaje supone forzar el estado finalizado del mismo, es decir, ignorar el error que está informando. Esta opción sólo debería contemplarse en aquellos casos en los que se haya solucionado el error de forma manual en ambas bases de datos relacionadas con el mensaje (Central y Tienda). De no solucionarse el error podríamos tener una discrepancia de datos entre ambos nodos.
  * Reenviar mensaje: establece como pendiente el mensaje, propiciando que el servicio lo vuelva a procesar. Esta opción es la correcta tras detectar, analizar y solucionar el motivo subyacente al error. 

![](../../../docs_assets/images/KrspvV7NQYNt8jtHViG5yBL84BgO7juDeA.png)

Pulsando dos veces con el ratón sobre cualquiera de los registros del listado se abre un visualizador del XML asociado al mensaje.

![](../../../docs_assets/images/k9UPgkilQJ6xIzmosKw9KQl-wDV1qqAjgA.png)