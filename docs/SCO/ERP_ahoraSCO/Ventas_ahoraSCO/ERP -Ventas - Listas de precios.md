# ERP -Ventas - Listas de precios

Los artículos se agrupan en listas de precios, que luego se asocian a los clientes. Veamos a continuación cómo se gestionan las listas de precios en AHORA . 

Las listas de precios constituyen una colección, de forma que podremos filtrar y buscar en una lista de precios. Todo artículo dado de alta en la aplicación se puede asociar a una o varias listas de precios. La pantalla para ver las listas de precios es como sigue:

![](../../../docs_assets/images/1jV2PE5W8FCeJTjh5AE-ku_tEQlbxAUsdA.png)

Pantalla de lista de precios

En esta pantalla podemos ver los artículos y los precios de éstos. La parte superior de la pantalla es un filtro, mediante el cual podremos hacer búsquedas sobre los artículos que nos muestra la pantalla. Los campos que nos aparecen en esta pantalla son los siguientes:

· Id Familia: Código de la familia a la que pertenece el artículo.

· Id Artículo: Código del artículo.

· Descripción: Descripción del artículo.

· U. Mín: Unidades mínimas de venta del artículo.

· Desde U: Este campo nos permite establecer intervalos de precios en las tarifas de venta. Por ejemplo desde 0 a 100 unidades: 10€; desde 100 a 500: 8€;...

· Marca: marca del artículo.

· Dto1: primer descuento aplicado. En fase de instalación y configuración del programa se puede marcar para trabajar con hasta cinco descuentos.

· Precio: Precio de venta del artículo.

· Neto: Si el precio indicado ya tiene contemplado el descuento.

Además podremos aplicar aumentos o decrementos en los precios de los artículos. Y podremos acceder a los precios de cada uno de los artículos por si queremos modificarlos de forma individual:

![](../../../docs_assets/images/UmrdrzQRBeQie3rA53YMmFg8BfHJa6fUYg.png)

Precios de los artículos

La forma de incluir un artículo en una lista de precios, es añadiéndolo directamente en la lista o asignando la lista de precios y el precio en la ficha del artículo. Otra forma de hacerlo es añadiendo entradas en una lista de precios, mediante botón derecho del ratón en la pantalla de las listas de precios. 

Si nos vamos a la ficha del artículo, en la pestaña “Precios” podremos asignar una lista de precios o modificar su precio. Un artículo puede pertenecer a varias listas de precios:

![](../../../docs_assets/images/_vMzaeeHvIFqI8DsAS5TgVxniZ8sIT8N3A.png)

Un artículo puede pertenecer a varias listas de precios

  

Crear listas

Para crear una lista de precios, podemos partir de una lista de precios ya existente y podremos aplicar los cambios oportunos hasta llegar a la lista de precios que queramos conseguir. 

Existe un asistente que nos ayuda a la creación de una lista de precios:

![](../../../docs_assets/images/P7LN4HiNwk5HrCAK_LK4B-UvF-zO93Yqdg.png)

Asistente para crear nueva lista de precios

Una vez tenemos creada la lista de precios, podremos asignarla a un cliente, en la ficha del cliente:

![](../../../docs_assets/images/gVF7fUCbGrIYV4xwk2VkjI-NkYhbCchFDQ.png)

Asignación de lista de precios a un cliente

  

  

Actualizar listas

  

Las listas de precios se puede actualizar de diversas formas. Enumeramos algunas de las mas habituales:

  

  1. Desde la propia lista de precios. Como vimos en el punto anterior. 
  2. Desde la ficha del artículo. Donde podremos modificar el precio de un artículo en cada lista. 
  3. Desde el [ _importador de tarifas._](https://ayuda.ahora.es/erp/2026.03/ERP/Compras/ERP%20-%20Importador%20de%20tarifas/)
  4. Vinculándolas con las listas de compra. Funcionalidad conocida como listas de precios dinámicas.
  5. Vinculándolas a los costes de compra. Escandallos de  _precios por familia y por artículo._

  

  

Operativa estándar

El funcionamiento de la aplicación con las listas de precios es la siguiente: 

  

Cuando se introduce un artículo en un pedido de cliente, o una oferta, se revisa si el artículo esta presente en la lista de precios que tiene informado en la cabecera del documento :

  * Si el artículo esta presente en esta lista. Se le asignara el precio y descuento que tenga en esa lista. 
  * SI el artículo NO esta presente en esa lista. Se buscara el artículo en la lista por defecto (lista 0). Y se asignara el precio y descuento indicado en esa lista.
  * Si el artículo no esta ni en la lista de la cabecera ni en la lista cero o por defecto. El precio y descuento se quedaran a cero. 

  

En los documentos del cliente siempre aparecerá la lista de precios que tenga el cliente puesta en su ficha, y de cualquier forma ésta se podrá cambiar por otra. Esta acción únicamente modifica la lista de precios a aplicar para el documento donde se produzca el cambio, no afectando al cliente ni al resto de documentos que tenga el mismo.