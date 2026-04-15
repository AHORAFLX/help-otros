# FAQ - TPV - No muestra campo PVP en la tabla de líneas

Desde la versión 4.4.2300 Hotfix 20 la tabla de líneas del Ticket que modificó para permitir su personalización con el editor de grids [TPV - Editor de grids](../TPV%20-%20Personalizador/TPV%20-%20Editor%20de%20grids.md)

  

Tras esta modificación los campos mostrados se obtienen de forma directa de la vista asociada al grid, sin pasar por procedimientos previos de transformación de datos. Esto supone que el campo de precio que previamente se mostraba en función de parámetros de configuración, en concreto TPV_PRECIOS_CON_IVA , ya no sea aplicable.

  

Es decir, una TPV con el parámetro activo previo al H20 mostraba el campo PrecioIvaIncluido , mientras que sin el parámetro mostraba el campo Precio. Tras aplicar el H20 la tabla siempre muestra el campo Precio, siendo esta la estructura estándar de la tabla y requiriendo de su personalización para adecuarla a cualquier otra necesidad.

  

Para volver a mostrar de nuevo el campo con iva incluido hay que entrar en el personalizador y añadir PrecioIvaIncluido.

  

De igual forma, cualquier campo que se requiera se puede incluir desde el personalizador en cuestión de segundos.