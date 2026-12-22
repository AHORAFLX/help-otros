# FAQ - TPV - No salen todas las formas de pago al cobrar en AHORA TPV

Si el cliente tiene forma de pago contado solo aparecerán las formas de pago de contado o tarjeta para el cobro, aunque la caja tenga mas formas de pago asociadas. 

  

![](../../docs_assets/images/gtXWn8nDq_Tpl0AD2yXYA3WE_xeuuV8GFg.png)

  

  

En la siguiente captura se muestra la ventana de cobro y, resaltado en un recuadro naranja, las formas de pago que aparecen si el cliente tiene marcada la forma de pago contado en su ficha o si su forma de pago es considerada como contado.

  

![](../../docs_assets/images/md81fF7_IfmaeTv2_HkW96dU8UqcztQ1XQ.png)

  

  

En caso de tener seleccionado un cliente de crédito, salen las formas de pago que están asociadas la caja y además la forma de pago establecida en la ficha del cliente aunque esta no esté asociada en la caja. 

 * IMPORTANTE:

En caso de tener el parámetro TPV_USAR_DATOS_ECONOMICOS desactivado (OFF), la forma de pago del cliente de crédito saldrá pero al seleccionarla dará error ya que no se encuentra asociada a la caja. Este parámetro es de control para no permitir usar los datos económicos del cliente.

 *

![](../../docs_assets/images/VexNrL_LG9f3NmYLyunXXdZEV5ef1bnyBg.png)

  

 * NOTA: Si hay mas de tres formas de pago, aparece una barra de desplazamiento y unas flechas a ambos lados, para poder ver las formas de pago que no caben en la pantalla.

 *

![](../../docs_assets/images/-6nJxnrjVISojXRvsglwa3Yi857Wtumr8g.png)

  

  

Otro caso que puede suceder es que no esté bien definido el tipo de efecto en la base de datos, el tipo de efecto debe estar marcado como efectivo para que las formas de pago con el cliente de contado aparezcan, en caso de no estar definido así, solo saldrán cuando se haya seleccionado un cliente no contado. En este ejemplo visualizamos la forma de pago Talón a fecha factura.

  

![](../../docs_assets/images/-H6xVsZ15w0LRw7u-3BxlkS9VJhodh2wfQ.png)

  

En los tipos de efectos el ejemplo anterior se define en AHORA ERP desde el mantenimiento de tipos de efectos y se marca según vemos en la captura a continuación.

  

![](../../docs_assets/images/W98zFymeJzidrpPsmFDe5ajo56hXcG2I3A.png)