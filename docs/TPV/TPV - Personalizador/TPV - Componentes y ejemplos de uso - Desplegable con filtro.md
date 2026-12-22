# TPV - Componentes y ejemplos de uso - Desplegable con filtro

El desplegable con filtro es un componente que se puede localizar dentro de la sección componentes y con el nombre de Desplegable con filtro, este componente es utilizado para realizar una búsqueda sobre una colección de datos (vista o tabla de la base de datos) y seleccionar un único registro sobre la misma.

  

![](../../docs_assets/images/9T9e41aYI3J11NfP48Pend--8lyC55t_jg.png)

  

En este ejemplo se utiliza para el campo Cliente en el modelo de Generar Anticipo. 

  

![](../../docs_assets/images/CfGQOGTQf2lq1nuUx0S5hyd6eflwfcS3yg.png)

Una vez aplicado el diseño, se deben informar una serie de valores en la sección de Parametría como son: 

  * Requerido - > Check que indica si se trata de un campo requerido.
  * Descripción- > Es el nombre que vamos a visualizar en el esquema del modelo.
  * Nombre- > El nombre que le vamos a dar al despegable
  * Valor - > Si se quiere poner un valor por defecto en el campo al abrir el modelo (por ejemplo un 00001 cargaría el cliente CONTADO TPV de los datos de demo).
  * Label - > Etiqueta
  * Origen de datos(1)- > Es la tabla o vista de donde se van a obtener los datos para cargar en este desplegable
  * Filtro - > Con el filtro que se indica en el ejemplo del campo Desplegable Contactos, se van a obtener los contactos del cliente seleccionado en el desplegable anterior.  
  
![](../../docs_assets/images/hTYgBVse0r7GV1BpiWobvjgicFSIw8iDUg.png)

  

  * Campos(2)- > Los campos sobre los que se puede filtrar en este desplegable. Siempre deben indicarse dos campos, el primero es el campo identificador y el segundo la descripción y el que se mostrará.

 * NOTA:

Para poder visualizar mas de dos campos, se debe crear un campo concatenado en la vista.

 *