# TPV - Menú de configuración - Configurador de caja

Desde la versión 4.4.2400.16 se implementa una mejora de UX/UI con respecto al configurador de la caja. Se ha centralizado dentro de AHORA TPV la configuración de entorno y caja. En este artículo se explican las opciones disponibles dentro de la opción de menú Configurar Caja.

  

En este vídeo puedes ver de forma rápida como configurar una caja.

<div class="video-wrapper"><iframe src="https://www.youtube.com/embed/t3jBWWGoo9Q?&amp;wmode=opaque" title="YouTube video player" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>

  

  

Para modificar la configuración de la caja, se accede al panel de menú y se pulsa sobre el menú configurar.

  

![](../../docs_assets/images/2TW7pMmwFLHycF__NAks5z2TjPycwv8XFw.png)

  

Al pulsar sobre esta opción de menú, se abre la ventana del "Configurador de caja". Esta pantalla se divide en 3 secciones:

1 - Cabecera: Donde se muestran los datos de la caja y de la empresa. 

2 - Pestañas o Tabs: General, Series, listados.

3 - Pie: Se encuentran de forma fija los campos de tipo check que permiten activar o desactivar el cambio de usuario. 

Checks: Modificar empleado, empleado asociado a login: son utilizados para realizar el cambio rápido de empleado. Consulta el artículo [ _TPV - Multiusuario_](../TPV%20-%20Inicio%20de%20sesión%20y%20preparar%20entorno%20de%20trabajo/TPV%20-%20Multiusuario.md) __ para ampliar información.

En la parte inferior central inferior, se ubican los botones "Guardar" y "Cancelar". 

  

![](../../docs_assets/images/NtpEd6h8Q-tXKShq-hF9J5-KGyVp8SoR9w.png)

  

Los datos que se pueden modificar de la cabecera (1) son el nombre de la caja y las observaciones. 

  

En la pestaña "General" se pueden modificar:

  * Almacén asociado a la caja, escogiendo del desplegable los almacenes dados de alta en la base de datos.
  * La domiciliación de la caja
  * La tarifa o lista de precios asociada a la caja
  * El empleado asociado a la caja
  * El cliente genérico con forma de pago contado que queda asociado a la caja.

  

  

A continuación en la pestaña "Series" , se pueden modificar cada una de las series que intervienen en la caja, se despliega desde la flecha y se selecciona la serie escogida.

  * Serie Ticket : serie de facturación de los tickets y facturas que se generan desde esa caja.
  * Serie Alternativa : se debe indicar en este campo el mismo valor que se indica en el campo Serie Ticket.
  * Serie Fac. Simplificada : se debe indicar en este campo la serie de la factura simplificada.
  * Serie de rectificativas : es la serie que se utilizará a la hora de hacer abonos de una factura (facturas rectificativas). se debe indicar en este campo la serie de la factura rectificativa, la cual debe estar dada de alta y marcada con el check de rectificativa.
  * Serie Rect. Simp. : es la serie que se utilizará a la hora de hacer abonos de una factura simplificada (facturas rectificativas). se debe indicar en este campo la serie de la factura rectificativa, la cual debe estar dada de alta y marcada con el check de rectificativa.
  * Serie Alb.: Sólo aplicable si se trabaja en modo Albarán (desaconsejado). Se indicará la serie utilizada para albaranes.
  * Serie Fact.: Sólo aplicable si se trabaja en modo Alabarán (Desaconsejado). Se indicará la serie utilizada para albaranes.

  

![](../../docs_assets/images/cCQSNFZ3a1rW3ZtKFHMbMoPmiVV5QK8rnA.png)

  

    
    
    IMPORTANTE:
    Los combos tienen filtros de series por delegación de la caja. Si no aparece ninguna serie en esta pantalla será porque no hay ninguna serie definida para la delegación asociada a la caja.

  

  

En la pestaña "Listados" se definen los distintos listados que se van a emitir desde el TPV. Los listados que se pueden definir son tanto CEESI LISTADOS, informes de “Crystal Reports” y Modelos imprimibles.

  

![](../../docs_assets/images/09tdA4FkpV8ozevdrCJpbO_kU_uaJKdxxw.png)