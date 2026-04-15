# ERP - Estados del Stock

Cuando veamos el stock de un artículo, este siempre esta compuestos por los mismo conceptos. Los cuales repasaremos en este artículo. 

  

Tendremos la opción de ver y consultar la información del estado del stock desde múltiples formularios. En este ejemplo lo veremos desde la ficha del artículo. 

  

  

![](../../../docs_assets/images/NZSmIIKBhkFfOS5kIUBroOyMMkkIM4Ll3Q.png)

  

El Stock se mantiene y calcula de manera individual en cada uno de los almacenes por donde el artículo haya pasado , El stock del artículo tiene tres valores.

  

  * Stock. Este es el stock real actual en ese almacén.
  * Stock Pedido. Indica el total de unidades que tenemos pendientes de recibir o de producir. Es decir, que hay pedidos de compra ya realizados, pero que aún no han entrado al almacén. 
  * Stock reservado. Indica el total de unidades que ya tenemos comprometidas en pedidos de venta, partes de trabajo u ordenes de producción, pero que aún no hemos consumido o enviado. Cuando se confirme, este se restaría del Stock real. 

En algunos formularios, también mostramos el stock disponible o virtual. El cual se calcula de la siguiente forma. 

  

Stock + Stock Pedido - Stock Reservado

  

Desde el formulario de un artículo, adicionalmente podremos informar del stock máximo o mínimo que deseamos tenga el artículo en cada almacén. Dicha información la podremos usar posteriormente para establecer controles o realizar compras. Por ejemplo, crear buscadores en el DashBoard que nos indiquen que un articulo esta por debajo de su stock mínimo. Artículo buscadores