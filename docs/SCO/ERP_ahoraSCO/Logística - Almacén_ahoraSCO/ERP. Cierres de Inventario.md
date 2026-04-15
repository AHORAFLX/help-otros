# ERP. Cierres de Inventario.

El cierre de inventario es la herramienta que nos permite calcular el valor de nuestro stock a una fecha dada, Adicionalmente nos permitirá bloquear nuestros almacenes, de manera que nada pueda alterarlo. 

  

Por tanto un cierre de inventario tiene 3 estados posibles. 

  * Generado. Se calcula el stock del cada artículo en cada almacén. 
  * Valorado. Se calcula el valor de cada articulo en cada almacén. 
  * Validado. Se bloquea el almacén. De manera que no se podrán hacer más movimientos de stock en ese almacén a una fecha anterior al cierre. Si no se bloquease, en el momento que se detectase un movimiento a fecha anterior, el cierre se marcaría como inconsistente y ya no podría validarse. Ya que la valoración ya no sería correcta. 

  

Se ha de considerar que al generar un cierre, no se tomaran en consideración los almacenes que estén marcados como que no entran en costes. Esto ocurre por ejemplo en los almacenes de depósito de proveedor (ver artículo) ya que el stock que hay en estos almacenes no suele formar parte de nuestro stock propio.

  

![](../../../docs_assets/images/hUSqNMPo1zCxWlAjWiJ_Jw01lxXzxMycgA.png)

  

  

A la hora de validarlo, el sistema valora siempre cada articulo y almacén por 4 criterios que tenemos disponibles en el menú ver.

  * Upc Último precio de compra
  * Pmc Precio medio de compra
  * Pmpc Precio medio de compra ponderado
  * Fifo Criterio FIFO, el primero que entra, el primero que sale. 

  

Podremos marcar los criterios que queremos ver en la valoración.

  

![](../../../docs_assets/images/Si6Up5xdN3s4b_KiT7E4shlem05844RQpg.png)

  

Junto al stock de cada artículo, veremos lavaloraciónpor el o los criterios seleccionados. 

  

En el caso de que el articulo gestione Lotes, números de serie o propiedades. Cuando lo marquemos en la grid superior, veremos en la grid inferior el detalle del stock y valoración de los lotes, series o propiedades que componen su stock. 

![](../../../docs_assets/images/5OsTLA0NrHmm_GdmzzsEQoMx6wF78Wkn7A.png)

  

  

Como calcular un cierre

  

Antes de realizar el proceso de calcular debemos tener claro los siguientes conceptos: cómo calculamos el coste medio y cómo calculamos el coste medio ponderado. Para ello tenemos un parámetro llamado COSTES_MEDIOS_PONDERADOS_POR_STOCKS que dependiendo de su valor reflejará el coste del artículo de una u otra forma. (El coste del artículo lo podemos ver en el formulario del artículo Ver --> Explotación) 

Ejemplo: 

<table border="0" cellpadding="0" cellspacing="0" width="903"><tbody><tr><td class="xl67" colspan="5" width="47.36842105263158%">COSTES_MEDIOS_PONDERADOS_POR_STOCKS a OFF</td><td class="xl65" width="9.473684210526315%"><br/></td><td class="xl65" width="9.473684210526315%"><br/></td><td class="xl65" width="8.421052631578947%"><br/></td><td class="xl65" width="8.421052631578947%"><br/></td><td class="xl65" width="8.421052631578947%"><br/></td><td class="xl65" width="8.421052631578947%"><br/></td></tr><tr><td class="xl66"><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td class="xl66" colspan="8">No importa el stock, el coste se calcula mediante una media aritmética: Coste Total / Cantidad Total<br/>∑ (Precio * Cantidad) / Cantidad Total<br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td class="xl66"><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td class="xl66">Ejemplo:</td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td class="xl66"><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td class="xl66">Movimiento</td><td>Fecha</td><td>Cantidad</td><td>Coste Unitario</td><td>Cantidad Total</td><td>Coste Total</td><td>Coste Medio</td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td class="xl66">Compra</td><td align="right">01-ene</td><td align="right">100</td><td align="right">5</td><td align="right">100</td><td align="right">500</td><td align="right">5</td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td class="xl66">Compra</td><td align="right">02-ene</td><td align="right">200</td><td align="right">6</td><td align="right">300</td><td align="right">1700</td><td align="right"><strong>5,66</strong></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td class="xl65" colspan="5">COSTES_MEDIOS_PONDERADOS_POR_STOCKS a ON</td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td colspan="11">Se calcula en base al stock, la fórmula es:<br/>((CosteAnteriorxStockAnterior)+(CosteUnitarioOperacionxCantidadOperacion))/ StockPosterior</td></tr><tr><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td>Ejemplo:</td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td>Movimiento</td><td>Fecha</td><td>Cantidad</td><td>Coste Unitario</td><td>Stock</td><td>Coste Medio</td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td>Compra</td><td align="right" class="xl68">01-ene</td><td align="right">100</td><td align="right">5</td><td align="right">100</td><td align="right">5</td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td><strong>Venta</strong></td><td align="right" class="xl68">02-ene</td><td align="right">50</td><td><br/></td><td align="right">50</td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td>Compra</td><td align="right" class="xl68">03-ene</td><td align="right">200</td><td align="right">6</td><td align="right">250</td><td align="right"><strong>5,8</strong></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td class="xl65">NOTA:</td><td class="xl65" colspan="10">A TODOS LOS EFECTOS, TODOS LOS MOVIMIENTOS REALIZADOS EN UN DIA SE COMPUTAN<br/>COMO UNA ÚNICA OPERACIÓN<br/><br/></td></tr></tbody></table>

 

En la parte inferior dejo el excel utilizado.

  

Después de este paréntesis, seguimos con el proceso de cierre de inventario.

Cuando se pulsa el botón GENERAR en el Cierre de Inventario, la aplicación llevará a cabo el cálculo de la cifra de stock a Fecha de Cierre.

  

![](../../../docs_assets/images/8K7Z4Yqsj9tOWvBPF8HpsW1jkMtQREN5xA.png)

  

Existen dos opciones: 

  1. No existe un cierre anterior. Se trata del primer cierre.
  2. Existe un cierre de inventario anterior en estado VALIDADO.

  

En el primer caso, se tomarán los movimientos de almacén registrados en el histórico de movimientos y se sumarán sus cantidades teniendo en cuenta si son entradas o salidas. El resultado es la cifra de stock que aparecerá en el cierre para esa fecha, y debe coincidir con la cifra del Total de Unidades en el histórico usando como Fecha Valor tope la indicada en el Cierre de Inventario.

  

![](../../../docs_assets/images/D8egvxJuNqpEYo3hLUkq2nKqPJ-FC2X4_A.png)

  

En el segundo caso, se partirá de la cifra de stock que aparece para cada artículo en el cierre de inventario anterior. A dicha cifra se le suma el resultado de acumular los movimientos existentes en el histórico de movimientos para cada artículo desde la fecha del último cierre hasta la fecha del cierre que estamos generando.