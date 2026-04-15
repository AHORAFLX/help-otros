# TPV - Editor de modelos

Si abrimos el menú desplegable de los 3 puntos en la parte superior derecha del entorno de trabajo y seleccionamos la opción de Modelos nos permitirá editar las vistas de la aplicación.

  

  

![](../../docs_assets/images/h4fvOVLMemV1uApXjoDrqPauIOr_uq81IQ.png)

  

  

Nos aparecerá la pantalla principal de la edición de modelos:

  

![](../../docs_assets/images/Z2z3JJyDgNlU5fOvCgL8vA38syCW7bMH8Q.png)

  

  

Encontramos la zona de visualización o zona central de la ventana, y la zona de edición, situada a la derecha de la misma.

  

En la zona de visualización tenemos el espacio donde se verán los elementos que se estén editando. Si seleccionamos un elemento podremos editar sus propiedades y estilo en el panel derecho de edición. En la captura de abajo hemos añadido una sección y dentro de la sección un campo de texto que ha sido seleccionado. 

  

En la zona de visualización se trabaja sobre el área de fondo gris, permitiendo, así, que el aspecto de diseño sea lo más fiel al aspecto final.

  

  

![](../../docs_assets/images/d-JAS9k1wO1mO2MLy_Di5j1nY9yZVUDd1g.png)

  

  

En la zona de edición disponemos de un espacio compuesto de distintas secciones en forma de desplegable que se encargarán del proceso de edición de los elementos.

  

Tenemos las siguientes opciones:

  

  

![](../../docs_assets/images/jfTMMcqIboEkEEcxNl8hsvQh1DDos2z-5w.png)

  

  1. Desplegable de selección de modelo : permite elegir el componente que se quiere editar. Se mostrarán tanto los modelos estándar con el símbolo de la rueda dentada o engranaje, y los personalizados con un icono de lápiz. En verde se destaca el modelo que actualmente está activo y en uso en la TPV.  
  
![](../../docs_assets/images/sMlNSajT5twAn9l_l9j0bj9wLxnYcf2CAA.png)  

  2. Datos del modelo : Encontramos toda la información referente al modelo.
     * _Activado / Desactivado_ : indica si el modelo está o no activo.
     * _Tipo_ : indica el tipo del modelo. Puede ser de entorno o una ventana de petición de datos.
     * _Descripción_ : la descripción del modelo. Será el nombre que se vea en la lista desplegable de modelos, tanto para seleccionar el modelo a la hora de editarlo, como para seleccionarlo para ser mostrado por un subproceso.
     * _Descripción extendida_ : descripción larga del modelo. Únicamente visible en esta ventana.
     * _Origen de datos_ : indica la tabla o vista donde obtendrá la información el modelo.
     * _Filtro_ : indica el filtro que se usa sobre el origen de datos.  
![](../../docs_assets/images/wGFXKpW14EEURVYLsGm2i759l4eSkSPNrA.png)  

  3. Esquema del modelo: Encontramos una representación en forma de árbol de la estructura del modelo.  
En la captura de abajo podemos ver que el modelo está compuesto de un frame principal que contiene una sección y un input de texto. Si pulsamos sobre un elemento se resaltará en la pantalla de visualización izquierda. También podemos pulsar en el icono de la papelera para eliminar el elemento.  
  
![](../../docs_assets/images/mMb6-p0CelxS27rTp8akZ0T2lOpcGX9n2A.png)  

  4. Componentes: en este desplegable encontramos una serie de componentes que podremos añadir. Hay que tener en cuenta que las opciones que aparecerán habilitadas se basan en el elemento que tengamos seleccionado de la ventana de visualización izquierda. Esto es, si hemos seleccionado una sección como en la captura de abajo no podremos añadir un frame ya que no es posible añadir componentes "padre" en los componentes "hijos". Tampoco sería posible añadir ningún componente si, por ejemplo, tenemos seleccionado un componente de último nivel, esto es: inputs, labels, selector de fechas etc. Veremos posteriormente cada uno de los componentes que se pueden añadir. Para navegar por componentes una vez llamado el modelo desde el TPV, se hará mediante el tabulador, además, desde la versión 4.4.2300 hotfix 24 también se puede navegar de un componente a otro pulsando la tecla intro.  
  
![](../../docs_assets/images/Tnu7V2xsQ8jKOnKi9LeUnS2UVSElsG4sGw.png)
     * Frame: únicamente puede haber un frame en cada modelo.
       * _Frame flotante_ : añade un marco modal  que actuará de contenedor principal del modelo. Desde la versión 4.4.2400.92 el frame flotante da la capacidad de permitir mover la ventana pinchando en la cabecera y arrastrando la ventana. Sólo aplicable a las nuevas personalizaciones.
       * _Frame_ : añade un marco incrustado  que actuará de contenedor principal del modelo. 
     * Sección: un modelo debe tener, al menos, una sección.
       * _Sección_ : una sección es un espacio dentro de un frame que contiene componentes dentro de él. Es necesaria para poder añadir componentes. Una sección puede contener, a su vez, otras secciones dentro.
     * Componente: los componentes deben estar dentro de una sección. Una misma sección puede contener varios componentes y componentes web.
       * _Input_ : campo de texto.
       * _Ahora menú_ : menú estándar o personalizado.
       * _Título_ : añade un título.
       * _Label_ : añade una etiqueta.
       * _Párrafo_ : añade un cuadro de texto.
       * _Selector de caja_ : añade un componente de checkbox.
       * _Grid_ : añade un componente de tipo tabla, igual a los utilizados en los buscadores de la TPV para visualizar la información.
       * _Desplegable con filtro: añade un desplegable de selección de objetos donde puede asignarse un origen de datos y un filtro. Este filtro debe ser con formato SQL, por ejemplo _IdFamila ='0'_._
       * _Iframe_ : añade un marco donde pueden ser incrustadas otras páginas html externas a la TPV.
       * _Imagen_ : añade un componente para cargar imágenes.
       * _Switch_ : añade un componente de tipo switch para alternar entre dos estados.
       * _Componente programado_ : añade un marco donde se pueden colocar componentes programados en el apartado "Componentes" del menú desplegable en la parte superior derecha.
       * _Textarea_ : añade un campo de texto multilínea para almacenar en base de datos textos largos con saltos de línea. Incluido en la versión 4.4.2400.92
       *  _SimpleGrid_ : Incluido en la versión 5.0.0.4 , añade un componente de tipo tabla, similar al _Grid_ , pero con funcionalidad reducida a cambio de un mejor rendimiento en su uso mientras el número de registros no sea demasiado elevado. El número de registros que se consideran "elevados" dependerá de las capacidades de cada equipo, pero normalmente son aproximadamente 1000 registros. No es recomendable su uso si se acerca y/o sobrepasa el límite, ya que se cargan todos los registros obtenidos aunque no sean visibles, y al cargar demasiados registros, causa una bajada de velocidad de carga que podría llegar a empeorar el rendimiento en comparación con el uso del componente _Grid_. Usar este componente implica que no se podrán utilizar las siguientes funcionalidades del _Grid_ :
         1. Impresión desde menús de grid
         2. Redimensión de columnas
         3. Paginación
         4. Filtrado de columna
         5. Recarga manual
         6. Edición de línea
         7. Exportación a pdf y excel
     * Componente web:los componentes web deben estar dentro de una sección. Una misma sección puede contener varioscomponentes y componentes web .
       *  _Barra de herramientas_ : añade la barra de herramientas de ahora tpv, es decir, la cabecera de la TPV que contiene el logo, la fecha y hora, el botón Salir etc.
       * _Lista Tickets_ : añade el componente de lista de tickets de ahora tpv
       *  _Buscador simple_ : añade el componente de búsqueda de artículos.
       * _Desglose ticket_ : añade la pantalla del desglose de ticket.
       * _Buscador de familias_ : añade el componente de búsqueda por familias.
       * _Inserción línea de ticket_ : añade el componente de introducción de línea del ticket.  
  

  5. Diseño: aquí se puede dar formato a cada uno de los componentes añadidos. Está dividido en dos secciones: distribución y tamaño y fuente
     * Distribución: las opciones variarán según el elemento seleccionado. El frame y la sección o secciones del modelo tendrán unas opciones y los componentes otras.
       * _Visualización_ : flexible, en bloque o ninguna. Si se selecciona bloque o ninguna, únicamente se mostrará la opción Desbordamiento.
       * _Dirección_ : horizontal o vertical. Indica si los componentes se van a añadir uno al lado de otro o debajo. 
       *  _Cobertura_ : en línea o multilínea. Indica si los componentes se pueden mostrar en más de una línea. 
       *  _Justificado_ : hace referencia a la alineación horizontal.
       * _Alineación_ : hace referencia a la alineación vertical. 
       *  _Desbordamiento_ : determina qué pasa cuando un componente no cabe en el espacio destinado.
     * Tamaño y fuente: en algunas propiedades hay que indicar la unidad de medida: píxeles, % (sobre el tamaño de su contenedor), em, vports y cm. 
       * _Ancho y Alto_ : tamaño del componente. 
       *  _Min Ancho y Min Alto_ :  aunque no necesite tanto tamaño, siempre tendrá, al menos, el indicado aquí.
       * _Max Ancho y Max Alto_ : no sobrepasará estos valores, aunque sea necesario.
       * _Fuente e Índice Z_ :  tamaño de la fuente y el orden cuando de superpone con otro componente.
       * _Alineación de texto:_ izquierda, centrado, derecha y justificado.
       * _Formato de fuente_ : negrita, cursiva, subrayado y tachado.
       * _Fuente y Fondo_ : hace referencia a los colores. Se pueden seleccionar de una caja de colores o indicar el valor en hexadecimal, RGBA o HSLA.
       * _Margen_ : indica el margen del componente. 
       * _Borde_ : si tiene borde, su tamaño, estilo y color.
       * _Radio_ : si se van a redondear las esquinas. 
       * _Relleno_ : hace referencia al relleno por todos los lados del elemento.   
  
  

  6. Parametría: al seleccionar un elemento y desplegar el apartado de parametría veremos una serie de opciones de configuración del elemento. Las opciones aparecen en función del elemento que vayamos a editar. Por ejemplo, continuando con la captura del input de arriba, vemos que aparecen las siguientes opciones:
     * _Id_ : campo identificador del elemento no modificable.
     * _Requerido_ : indica si el elemento será obligatorio que contenga valor.
     * _Solo lectura_ : indica si el elemento será o no editable. En el caso de los combos el efecto en la TPV será la presentación automática del combo como un campo de tipo texto, facilitando la lectura del mismo al eliminar
     *  _Enfocable_ : indica si se podrá acceder al elemento mediante pulsaciones de tabulador o intro. Esta propiedad está disponible desde la versión 4.4.2300 hotfix 24 y únicamente para componentes de tipo Ahora menú.
     * _Descripción_ : indica la descripción del elemento, esta descripción se utiliza para identificar visualmente al componente en otros aspectos de la edición, como por ejemplo, en la sección de "Esquema del modelo".
     * _Nombre_ : indica el nombre del elemento que llegará a la base de datos, por ejemplo, en el formulario de alta de cliente si queremos que este input represente el _"IdCliente"_ será en el name donde se tendrá que poner _"IdCliente"_.
     * _Valor_ : valor del elemento. Puede ser estático: "00001" o asignar una variable con el signo arroba (@) delante. Continuando con el ejemplo del IdCliente anterior, si en valor indicamos "_@IdCliente_ " obviareá el campo _name_ y utilizará el valor con la variable _@IdCliente_ como campo enlazado de los datos de Ahora TPV para la información de la base de datos. También se puede asignar variables de objetos de la aplicación con el formato _"@nombreObjeto.NombrePropiedad"_. Un ejemplo podría ser acceder a la propiedad _IdCaja_ del objeto _"Caja"_. Esto lo haríamos indicando el siguiente valor: _"@Caja.IdCaja"._
     * _Label_ : Texto de la etiqueta del elemento.
     * _Tipo:_ Tipo de dato del elemento. (Texto, Número, Cantidad, Descuento, Precio, Teléfono, Email, Código postal, DNI, URL o contraseña, Precio moneda (desde la versión 5.0.0 hotfix 22)) ). 

  

Por último en la parte inferior derecha del editor encontramos tres botones: Guardar, Eliminar y Clonar.

  * El botón Guardar guardará el modelo actual en la base de datos.
  * El botón Eliminar solo aparece cuando estemos editando modelos personalizados ya guardados y eliminará el modelo en cuestión.
  * El botón Clonar permite crear un modelo totalmente idéntico al actual pero sin estar vinculado al modelo original estándar. Esta utilidad es especialmente útil para partir de un modelo existente a la hora de crear modelos personalizados independientes, ahorrando el trabajo de partir de una pantalla en blanco.