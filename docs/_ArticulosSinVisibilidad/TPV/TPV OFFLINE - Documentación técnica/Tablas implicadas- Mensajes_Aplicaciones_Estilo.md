# Tablas implicadas: Mensajes_Aplicaciones_Estilo

Tabla utilizada para guardar las posiciones relativas de los nodos mostrados en el módulo de comunicación de Techfun. Con el fin de organizar visualmente la estructura de comunicación, se permite al usuario colocar en la pantalla los diferentes nodos (Central y Tiendas), guardándose las posiciones.

  

![](../../../docs_assets/images/6ZVQKtf9KdcooyVNYQAW-OwLRDf4j1R4aw.png)

  

Los campos de la tabla son:

  * IdAplicacion : es el IdAplicacion de la tabla Mensajes_Aplicaciones. Representa el nodo visual del módulo de comunicaciones.
  * Superior : coordenada X para calcular la posición del nodo.
  * Izquierdo : coordenada Y para calcular la posición del nodo.
  *   

Con las coordenadas superior e izquierda se busca la intersección para pintar el nodo en pantalla.