# ERP - Consulta de Stocks

Desde el menú de almacén podremos acceder al formulario de consulta de stocks. También podremos acceder desde el menú superior. --> Stocks. 

  

![](../../../docs_assets/images/83pB-LhplbU3uAcojh3ol97FFrQj2vjssA.png)

  

Desde un artículo, también tendremos acceso a la misma información. Pero solo veremos la del propio articulo. 

  

Formulario de stocks

  

Al igual que el formulario de histórico de movimientos, este formulario esta compuesto principalmente por 3 partes. 

  

  * Zona de filtros. Zona azul.  

  * Grid/s de resultados. Zona naranja.
  * Detalle de resultados.

  

![](../../../docs_assets/images/CgD3TmDuGDKYZ6h-TDi7LoQYYod_MjRTjg.png)Filtro

  

Es preciso indicar al menos un filtro para poder obtener resultados. Las opciones posibles son.

  * Articulo. Permite filtrar únicamente por un artículo.
  * Familia. Permite filtrar por una familia. Si filtramos por una familia que no sea de último nivel, veremos los artículos de todas sus familias hijas de ultimo nivel. 
  * Almacén. Permite filtrar el resultado por un único almacén. 
  * Lote. Permite filtrar el resultado por un único Lote. 
  * Serie. Permite filtrar el resultado por un único número de serie. 
  * Propiedades. Permite filtrar por artículos que tengan la propiedad filtrada. Si un artículo no tiene esa propiedad, no saldría en el resultado. Ver propiedades
  * Ver todos. No establece filtros sobre el conjunto de resultados. Viene marcado por defecto. 
  * Solo positivos. Filtra el resultado y solo muestra artículo con Stock mayor que cero. 
  * Distintos de cero. Filtra el resultado y solo muestra artículo con Stock cero. 

  

  

Grid de resultados

  

Muestra el resultado del filtro establecido. en tres pestañas.

  

![](../../../docs_assets/images/qtbwOOofO3MNdjaxksV44Dae623XPLVjAQ.png)

La primera que es la que sale por defecto, muestra todos los registros en los diferentes almacenes. 

La segunda o pestaña propiedades, muestra solo artículos que gestionan propiedades.

La tercera o series, muestra solo artículos con números de serie. 

  

Los campos que se muestran en la grid, corresponden a los diferentes estados posibles del stock, explicados en el siguiente artículo. Ver

  

Detalle de resultados

  

Si un artículo gestiona lotes o números de serie. En esta grid se mostrara el detalle de los lotes o números de serie que componen su stock. Se mostrar la composición de stock de cada Lote o número de serie. 

  

Dicho de otra manera, cuando un artículo gestiona lotes o números de serie. Su stock real es la suma del stock de los lotes o números de serie que lo componen. Ver ejemplo en la siguiente imagen. 

  

![](../../../docs_assets/images/fLeWCh-jArABbPhiZdkZMwJnM6IW2z7ZZg.png)