# FAQ - TPV - TPV Vieja esta generando una factura para cada ticket con los parámetros correctos activados.

Existen dos parámetros que indican el modo de trabajar con los ticket en TPV antigua y en AHORA TPV.

  

En primer lugar está el parámetro TPV_FACTURAR_POR_TICKET

  

![](../../docs_assets/images/XnU83IVv59a3l8JZoYwOXJArb-jXvGCJVw.png)

  

En segundo lugar y para mantener la compatibilidad con las TPV antiguas, es necesario activar el parámetro TPV_GENERARALBARANAUTO(Indica si se ha de generar un albarán actualizado cada vez que se genere un ticket).

  

Durante la venta de un ticket si el parámetro TPV_GENERARALBARANAUTO está a OFF, va a generar un pedido - albarán por cada venta que hagas y en el momento del cierre pasarán a estado factura no actualizada.

  

Por último, si estos dos parámetros se encuentran activos, hay que revisar que la casilla de selección 'Factura simplificada' de la empresa no esté activo.

  

![](../../docs_assets/images/owoPueH9IIxjbur0-Krx0JpIjHvaervfxQ.png)