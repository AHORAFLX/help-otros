# TPV - ERP - Evitar descuadre de 1 céntimo y mostrar los precios a PVP

Con el objetivo de evitar la duda del descuadre de un céntimo y saber configurar la TPV para que trabaje a PVP, se ha creado este artículo, donde se explica en un paso a paso sencillo a través de sencillas explicaciones y capturas el proceso de configuración previo.

Se debe activar el parámetro TPV_PRECIOS_CON_IVA requerido.


 * NOTA: Si quieres saber como realizar la configuración a PVP y activar el parámetro puedes consultar el [siguiente artículo.](TPV%20-%20Parámetros%20-%20Mostrar%20precios%20a%20PVP.md)


En la lista de precios, seleccionar el número de decimales para trabajar a mas de 4 decimales para evitar el descuadre de un céntimo.


La tarifa debe estar marcada para trabajar a PVP, a continuación pulsar guardar.


El parámetro de TPV TPV_DECIMALES_PRECIO   también debe estar configurado a mas de 4 decimales.
 

  

![](../../docs_assets/images/iblHKohvFeYor5hLIMyTAI-ATuMgAtY60A.png)

El objeto caja de estar configurado con  la tarifa que se haya marcado con PVP.


![](../../docs_assets/images/jnP63PqEtffZD133ls4X_itIGHiTcI_MZQ.png)

  
Por último, en el cliente CONTADO que se ha asignado a la caja se debe establecer el método de precio
 

![](../../docs_assets/images/attachment.png)

Con todos estos pasos completados, ya no se visualizará descuadre de un céntimo y los importes a PVP de la línea coincidirán con el total.