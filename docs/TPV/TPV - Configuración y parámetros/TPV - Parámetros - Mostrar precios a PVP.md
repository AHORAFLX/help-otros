# TPV - Parámetros - Mostrar precios a PVP

La activación del parámetro TPV_PRECIOS_CON_IVA, Indica si la TPV mostrará los precios con el impuesto incluido. La inserción y modificación de precios también se hará con el impuesto incluido.

  

Para activar este parámetro, seguiremos los mismos pasos que en el ejemplo anterior, accedemos a la configuración de parámetros desde elmenú de la aplicación → Administración → Parámetros de la aplicación. A continuación, buscaremos el parámetro arriba indicado y procederemos a activarlo marcando el campo de tipo check. 

  
![](../../docs_assets/images/W32LniewzvbKK479rLXtU6z6JHkBUnXOug.png)

  

Desde la versión 4.4.2300 Hotfix 20 , la tabla líneas que se visualiza en la TPV se modificó para permitir su personalización. Esta tabla muestra por defecto el campo Precio sin tener en cuenta el parámetro TPV_PRECIOS_CON_IVA. Para visualizar el precio con iva es necesario utilizar el editor de [grids](../TPV%20-%20Personalizador/TPV%20-%20Editor%20de%20grids.md) del personalizador para cambiar el campo Precio por el campo PrecioIVAincluido.

  

 * NOTA : Para evitar el descuadre de 1 céntimo, es necesario configurar la tarifa a PVP correctamente así como seguir unos pasos que se explican en el [siguiente artículo.](TPV%20-%20ERP%20-%20Evitar%20descuadre%20de%201%20céntimo%20y%20mostrar%20los%20precios%20a%20PVP.md)

 *