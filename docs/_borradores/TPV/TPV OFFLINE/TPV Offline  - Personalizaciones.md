# TPV Offline  - Personalizaciones

Existen dos formas de personalización en un entorno Offline:

  * Personalización centralizada.
  * Personalización local.

  

### Personalización Centralizada

  

Este tipo de personalización parte de la idea de realizar las personalizaciones en la base de datos de Central para que, posteriormente, dichas modificaciones se propaguen a todas las bases de datos satélites de la misma.

  

Para llevar a cabo este proceso de personalización es necesario tener creada una caja para la delegación de Central (IdDelegacion = 0), caja que estará configurada como "Online" y que trabajará directamente sobre la API y la base de datos de Central.

  

![](../../../docs_assets/images/_jQk4VVHq1-9fs-_xiMnNrwMQXG8A6KpAg.png)  

El entrar en el personalizador desde una TPV apuntando a la API de Central, en modo Online, y sobre la caja de Central, todas las modificaciones se realizarán y se propagarán con mensajes de forma transparente al usuario. 

  

Es necesario tener en cuenta que con este método se modificarán las personalizaciones que se pudieran haber llevado a cabo de forma local a cada TPV.

  

Es decir, si se entra con una TPV en modo offline y, por tanto, conectada a la base de datos Offline, al personalizar desde esta TPV se lleva a cabo una Personalización Local generando entradas en las tablas de tipo "PERS". Si posteriormente se accede a la caja de central y se personaliza, las mismas entradas "PERS" se propagarán a las tiendas modificando las que se hubieran creado previamente.

  

### Personalización Local

  

Para no limitar la posibilidad de aplicar diferentes personalizaciones a diversas delegaciones, se permite la creación de personalizaciones a nivel local para cada TPV o base de datos asociada a una delegación que no sea central.

  

Para ello hay que acceder a la TPV en modo "Offline", conectándose a la API y base de datos Offline asociada a la delegación/caja que se desee personalizar.

  

![](../../../docs_assets/images/ZiNVgFSAbrjBSDTDEkv8wb0q2f7kc9JEUw.png)  

Al entrar en el personalizador se estarán creando registros en la base de datos Offline y serán única y exclusivamente accesibles por las TPV's que utilicen esa misma base de datos.

  

Al igual que en el caso anterior, es recomendable que si se personaliza un TPV de forma local no se proceda a llevar a cabo personalizaciones centralizadas puesto que prevalecerían sobre las locales, modificando y dejando inconsistente las tablas asociadas.