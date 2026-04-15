# ERP - Solicitudes de compra

### Introducción y descripción

En el presente documento se explica la funcionalidad del formulario de solicitudes de compra.

Si en su sesión de AHORA ERP no tiene activas las solicitudes de compra, contacte con su administrador del ERP para que le dé acceso a dichos objetos o para que le indique los pasos a seguir. 

A rasgos generales, desde la solicitud de compra se podrá ver el stock del artículo solicitado. Además, se podrán asociar a pedidos de compra ya creados líneas de solicitudes, siempre y cuando sean del mismo proveedor.

## Formulario de solicitudes de compra

### Solicitudes de compra

Al crear una nueva solicitud de compra, obtenemos la siguiente ventana, que describimos a continuación.

### ![Solicitudes de compra](../../../docs_assets/images/kzHo8VOvA_Ni6qjNtvAemU2zIe0RfcYerA.png)

  1. El menú ‘Solicitud Compra’ se activará una vez esté guardada la solicitud. En dicho menú tenemos las siguientes opciones: Validar Solicitud, Copiar Versión, Generar Pedido, Generar Oferta y Añadir a Pedido Proveedor.
  2. Área de información de la solicitud. En ella se encuentran los datos relativos a la solicitud. Estos datos pueden ser modificados en todo momento.
  3. Grid de artículos : Aquí añadiremos tantos artículos como queramos solicitar.
  4. Grid de detalles: En esta parte podremos observar los detalles de la solicitud. Se desarrollan más adelante.
  5. Botonera: Al igual que en la mayoría de los formularios, tenemos los botones básicos para la solicitud de compra. Cabe destacar que, si todavía no se ha guardado la solicitud, únicamente veremos los botones de Guardar y Cerrar.
  6. En la barra de estado se informará del estado de la solicitud: Generada, Validada, rechazada o Finalizada.

### Menú Solicitud Compra

Este menú activará una vez esté guardada la solicitud. En dicho menú tenemos las siguientes opciones:

### ![Solicitudes de compra](../../../docs_assets/images/q3dRFQYDasO6Yv9HaFRlsv0npDkVopXD6w.png)

### Validar Solicitud

La solicitud deberá estar validada para poder generar un pedido a partir de una solicitud de compra o para añadir las líneas a un pedido de proveedor.

Al validar una solicitud, su estado pasará de Generada a Validada, lo que se podrá observar en la barra de estado del formulario.

### Desvalidar Solicitud

Esta opción de menú sólo aparecerá si la solicitud ha sido previamente validada y sustituirá a la entrada ‘Validar Solicitud’.

Al desvalidar una solicitud, su estado pasará de Validada a Generada de nuevo, lo que se podrá observar en la barra de estado del formulario.

### Copiar Versión

Con esta opción se incrementa en 1 la revisión de la solicitud de compra.

### Generar Pedido

Esta opción sólo estará habilitada una vez que se haya validado la solicitud. Obtendremos un pedido realizado al proveedor indicado en la columna correspondiente de la grid de artículos. La cantidad será la especificada en la columna Cantidad, por lo que es importante que el usuario que valide la petición revise este campo.

Una vez validada la petición, no se podrá cambiar la cantidad de las líneas, a no ser que se desvalide.

### Generar Oferta

Esta opción estará habilitada en todo momento. Obtendremos una oferta realizada al proveedor indicado en la columna correspondiente de la grid de artículos. Se indicará la cantidad especificada en la columna Cantidad, por lo que el usuario que genere la oferta debe revisar este campo.

### Añadir a Pedido Proveedor

Esta opción sólo estará habilitada una vez que se haya validado la solicitud.

Desde aquí podremos añadir la/s línea/s seleccionada/s a un pedido realizado previamente al proveedor indicado en la columna correspondiente de la grid de artículos, con la cantidad especificada en la columna Cantidad, por lo que el usuario que valide la petición debe revisar este campo. Es importante recordar que, una vez validada la petición no se podrá cambiar la cantidad de las líneas, a no ser que se desvalide.

Al seleccionar esta opción, obtendremos un listado con todos los pedidos de dicho proveedor. Tras seleccionar el pedido y pulsar en el botón ‘Aceptar’, se añadirán al pedido indicado tantas líneas como se hubiesen marcado previamente.

Si trabajamos con proyectos, y la solicitud está relacionada con un proyecto, el pedido debe estar relacionado con el mismo proyecto. En caso contrario, no saldrá en el formulario de selección de pedido de Proveedor.

### ![Solicitudes de compra](../../../docs_assets/images/09s0Nf83D0G1DdFMv7l53tscTHifkoWH7A.png)

### Área de información de la solicitud

En ella se encuentran los datos relativos a la solicitud. Estos datos pueden ser modificados en todo momento.

Como ya se ha comentado, si aquí se selecciona un proyecto y, posteriormente, queremos añadir alguna de las líneas de la solicitud a un pedido de proveedor existente, tanto el pedido como la solicitud deberán estar relacionados con el mismo proyecto.

### Grid de artículos

Aquí añadiremos tantos artículos como queramos solicitar. Una vez se haya validado la solicitud de compra, la grid quedará bloqueada, lo que impedirá añadir nuevas líneas o modificar las existentes.

El menú contextual de la grid tiene las siguientes opciones:

### ![Solicitudes de compra](../../../docs_assets/images/FRflRtANUbRut4oqW2LWj8vZ7CXmH_ccZQ.png)

Guardar: sólo estará activo cuando la línea esté en modo edición. Al seleccionar esta opción, se guardarán los cambios realizados en ella.

Eliminar: Se eliminará la línea de la solicitud de compra

Buscar: Permite realizar búsquedas en el texto de toda la grid. Al seleccionar esta opción, se mostrará la siguiente ventana.

### ![Solicitudes de compra](../../../docs_assets/images/p9E0c36s0wr5HOIU1qC0f96PdUDmsSz7tQ.png)

En esta ventana podemos indicar:

  * El texto a buscar.
  * El campo donde queremos buscar: Campo actual o Todos los campos.
  * La operación de comparación a utilizar: =, <, <=, >, >=, <>, como
  * La dirección de búsqueda: Arriba, Abajo, Desde el principio

### Grid de detalles

En esta parte podemos observar los detalles de cada línea de la solicitud.

Según el artículo seleccionado en la grid de artículos, veremos unas pestañas u otras.

  * Ofertas: Mostrará las ofertas generadas desde la solicitud actual.

### ![Solicitudes de compra](../../../docs_assets/images/f1fZrtED5dUfLsxnF2MSnF5F0MSXgBUEfA.png)

  * Stocks: Mostrará un registro para cada almacén con stock, así como con unidades pedidas a proveedor o reservadas para clientes. Si se trata de una máquina genérica, aquí mostrará la suma de los stocks de sus máquinas hijas. Si el artículo tuviera lotes, éstos saldrían aquí, mostrando una línea para cada lote con stock, indicando, además, el número de lote.

### ![Solicitudes de compra](../../../docs_assets/images/NJw5LUqTXlReLpWxoJ3hfGwrZ_Lr0s-1gA.png)

  * Series / Máquinas: Mostrará los números de serie o máquinas hijas en el almacén seleccionado en la pestaña de Stocks.

### ![Solicitudes de compra](../../../docs_assets/images/tr1l-4t7SSz_ouCTQXVPPzdAvlgBQOx-Hw.png)

### Botonera

Al igual que en la mayoría de los formularios, tenemos los botones básicos para la solicitud de compra. Cabe destacar que, si todavía no se ha guardado la solicitud, únicamente veremos los botones de Guardar y Cerrar.

### ![Solicitudes de compra](../../../docs_assets/images/dFklADnIX671AXOUuzuXGvUKOJ41zfuNHw.png)

### ![Solicitudes de compra](../../../docs_assets/images/u29kx5JNWAJQ8pNw4zyuzkob9K7-EaCRrQ.png)

### Barra de estado

Se informará del estado de la solicitud: Generada, Validada, rechazada o Finalizada. Cuando se crea una nueva solicitud y antes de guardarse, no se mostrará ningún estado.

### ![Solicitudes de compra](../../../docs_assets/images/1Pib4F1eJneNZUfMsML-SO45TVJgItb3fg.png)

## Problemas y Soluciones Frecuentes – FAQs

### No existen líneas seleccionadas para generar la oferta / el pedido

Este mensaje se mostrará si ha seleccionado la opción de menú ‘Generar oferta’ o ‘Generar pedido’, sin haber indicado con qué líneas quiere generar el nuevo documento.

### ![Solicitudes de compra](../../../docs_assets/images/X-jbGBBIha9PNRXBNkgcqYczI25yY6gQ3w.png)

### ![Solicitudes de compra](../../../docs_assets/images/LIimVpvhpOP_0bojbI34FJk-tZyZao2wRA.png)

### Es necesario seleccionar líneas de la solicitud con el mismo Proveedor y mismo Proyecto

### ![Solicitudes de compra](../../../docs_assets/images/U9BzJ7kfdSwAAVOP1jdDTLPjYw0Hip1a4Q.png)

Este mensaje se mostrará si hemos seleccionado líneas de proveedores diferentes o, siendo del mismo proveedor, de proyectos direfentes, y , a continuación, hemos hecho clic en la opción de menú