# ERP - Modelo 303 y operaciones fiscales

El objetivo del presente artículo es conocer de manera directa la gestión de operaciones fiscales dentro de Ahora-ERP en la versión 4.4.2100 H13, en adelante. El contenido del artículo consta del enlace del vídeo donde podemos revisar el circuito completo en cuanto al modelo 303 y las operaciones fiscales junto a la explicación de los puntos a destacar del circuito. 

  

En el vídeo, se revisará de forma gráfica cómo trabajar con operaciones fiscales, (OF en adelante) y todas las posibilidades que ofrece el programa para nuestro día a día, para luego generar el modelo fiscal 303, modelo que depende directamente de nuestra gestión con las operaciones fiscales.

  

Enlace al vídeo del circuito: [ _Modelo 303 | AHORA ERP v. 442100 | Webinar_](https://youtu.be/tC7m5sqskGA)

 * NOTA: Podemos trabajar con OF si trabajamos con el Plan Contable Español. Actualmente no lo tenemos implementado en plan andorrano o marroquí que son uno de los planos que nos podemos encontrar en la aplicación a la hora de configurar el entorno, pero extrapolarlo a otros planos contables se podría hacer ya que habría que repetir lo mismo que tenemos en cuanto a las operaciones fiscales y los modelos asociados a un Plan Contable concreto.

 *

  

Actualmente los campos relevantes para el cálculo de las OF son:

  * _IdPlan: Plan contable utilizado por la empresa que genera el registro_
  *  _IdImpuesto: Impuesto base (IVA,IGIC) de la delegación que genera el registro_
  *  _IdTipo: Libro de compras / ventas_
  *  _Inutilizada: Activa o no (operación fiscal)_
  * _Para el resto de condiciones, se evalúa el campo condición._

_  
_

  

  

La importancia de la naturaleza del artículo

  

Una de las condiciones a la hora de calcular la OF es la naturaleza del artículo. Es una parte muy importante cuando trabajamos con OF. 

Podemos establecer la naturaleza del artículo en la familia a la que pertenece el artículo, en la ficha del artículo o en la línea del pedido. Igual que las cuentas de compra y venta el artículo las puede heredar de la familia (Mantenimientos-familias), para la naturaleza por familia de un artículo es el mismo funcionamiento. Una vez que definimos la naturaleza del artículo sea a nivel de familia como a nivel de articulo o línea de pedido ya tenemos la primera piedra en la construcción de OF.

  

El orden de naturaleza que selecciona el programa para calcular la OF de la línea del documento, mira la naturaleza indicada en la familia, luego en la ficha del articulo (en caso de diferencia predomina la naturaleza en la ficha del articulo) y el tercer nivel es la naturaleza del articulo por línea de pedido que se puede cambiar si es necesario.

 * NOTA: Hay que tener cuidado en asociar artículos de bienes y servicios a la misma familia.

 *

Hay operaciones fiscales que identifican y diferencian los bienes o los servicios y también hay otras que no exigen que estén diferenciadas. Por ejemplo, para las operaciones a nivel nacional diferenciamos operaciones de compra de bienes y servicios, venta de bienes y venta de servicios. A nivel comunitario diferenciamos compra de bienes, compra de servicios, venta de bienes y venta de servicios.

  

  

Cambiar OF en una factura no actualizada y en el Libro de IVA

  

Una OF se puede cambiar o modificar en dos casos: en facturas generadas sin actualizar o una vez que la factura esta actualizada, sin necesidad de desactualizar todos los documentos de la factura, podemos cambiar la OF de la línea en el libro de IVA.

  

Cuando cambiamos una OF en el Libro de IVA se nos mostrará un aviso si estamos seguros de cambiar la operación. El cambio de una OF (bajo nuestra cuenta y riesgo) deja constancia del usuario que ha cambiado la OF, porque se guarda el registro de cambio por tablas, como una especie de auditoria. 

  

Al cambiar la OF provocamos que el cálculo del modelo correspondiente en el cual entre este registro (original) ahora vaya a parar a otra casilla del modelo probablemente o ni siquiera se muestre en el modelo.

  

  

  

Cómo generar periodos y modelos fiscales de un ejercicio contable

  

Ver artículo: [ERP - Obtención de los modelos fiscales](ERP%20-%20Obtención%20de%20los%20modelos%20fiscales.md)

  

  

  

  

MODELO 303: IVA. Autoliquidación.

  

Para generar el modelo 303 debemos acceder el periodo fiscal en el cual vamos a generar el modelo indicado. Podemos generar el modelo 303, como cualquier otro del periodo fiscal correspondiente desde varias opciones.

  

Una vez abierto el formulario del modelo 303, en la pestaña de “Definición” debemos seleccionar la definición del modelo que queremos escoger, que debería ser la última definición del modelo. 

 * NOTA : En los ejemplos podemos observar que la definición del modelo 303 que se utiliza como la última definición es " Modelo 303 Actualizado Octubre 2019 (Operaciones)". Debido a las actualizaciones y modificaciones que incorpora la AEAT en la definición del modelo, de forma regular se van añadiendo nuevas definiciones del modelo 303 en AHORA ERP y por ello como última definición del modelo del ejemplo es susceptible a futuros cambios.

 *

El siguiente paso es “Guardar” el modelo. Luego “Calculamos” el modelo, y si estamos conforme con los importes “Validaremos” el modelo. Paso seguido “Generamos” el archivo .txt del modelo para su presentación telemática, presentamos el modelo y lo contabilizamos.

  

  

<table style='border: medium; border-image: none; width: 750px; color: rgb(24, 50, 71); text-indent: 0px; font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif; font-size: 13px; font-weight: 400; border-collapse: collapse; cursor: default; max-width: 100%; box-sizing: border-box; border-spacing: 0px; empty-cells: show;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box;">Generar modelo 303 con la última definición</em></span></div></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><br style="box-sizing: border-box;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box;"><span style="box-sizing: border-box; font-size: 12px;">Calcular el Modelo 303</span></em></span></div></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><br style="box-sizing: border-box;"/><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791142" src="../../../docs_assets/images/Whtn-e3WK5K7D_yp6FkQYLqN4-iIwApD8w.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: 641px; max-width: 100%; box-sizing: content-box;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box;"><span style="box-sizing: border-box; font-size: 12px;">Validar el Modelo 303</span></em></span></div></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><br style="box-sizing: border-box;"/><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791165" src="../../../docs_assets/images/qT-Mn4iQrc1-zz91Ib008z5RqMBSKZCWkw.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: 645px; max-width: 100%; box-sizing: content-box;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box;"><span style="box-sizing: border-box; font-size: 12px;">Generar archivo .txt para presentación telemática del Modelo 303 a la AEAT</span></em></span></div></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791115" src="../../../docs_assets/images/UkJytZuDKRRCV8dcpan0xnERTJqyuXrIfQ.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: 642px; max-width: 100%; box-sizing: content-box;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box;"><span style="box-sizing: border-box; font-size: 12px;">Indicar en estado "presentado"el Modelo 303</span></em></span></div></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791119" src="../../../docs_assets/images/Lo9APgykfVeuv51jl2T2REt4GnoyzdQ71g.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: 649px; max-width: 100%; box-sizing: content-box;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791143" src="../../../docs_assets/images/ULfR7vFCy-tnnRM7wTh39rPG2fABSJDmbA.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: auto; max-width: 100%; box-sizing: content-box;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box;"><span style="box-sizing: border-box; font-size: 12px;">Liquidación de las subcuentas del IVA - Contabilizar Modelo 303</span></em></span></div></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791136" src="../../../docs_assets/images/NBhHdBni4wlPXLQ4NA_x4WidNRwLb0Me5A.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: 630px; max-width: 100%; box-sizing: content-box;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box;"><span style="box-sizing: border-box; font-size: 12px;">Solicitar Devolución del Modelo 303</span></em></span></div></td></tr></tbody></table>

 

  

  

  

  

Utilidades/comprobaciones de los importes de las casillas del Modelo 303:

  

  * Ver Datos de la casilla del Modelo 303: Devuelve los registros de IVA que se incluyen en la casilla del modelo de comprobación (en este caso casilla7).

  

<table style='border: medium; border-image: none; width: 750px; color: rgb(24, 50, 71); text-indent: 0px; font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif; font-size: 13px; font-weight: 400; border-collapse: collapse; cursor: default; max-width: 100%; box-sizing: border-box; border-spacing: 0px; empty-cells: show;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175); width: 749px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791147" src="../../../docs_assets/images/RbPPxy34oIW-hklUWOhyoAiyt0_uu6dDRw.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: auto; max-width: 100%; box-sizing: content-box;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175); width: 749px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791149" src="../../../docs_assets/images/_S-C85nC_h8xHnTC4h_WtoIgFIJtF9udFQ.png" style="border: 0px; border-image: none; width: auto; max-width: 100%; box-sizing: border-box;"/></span></td></tr></tbody></table>

 

  

  

  * Ver operaciones no incluidas: Muestra los registros de IVA que no se han incluido en el calculo del modelo 303, pero por su fecha de actualización del documento (factura) deberían estar incluidos. Por ejemplo, un caso correcto: "Ventas Exentas Nacionales".

<table style='border: medium; border-image: none; width: 750px; color: rgb(24, 50, 71); text-indent: 0px; font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif; font-size: 13px; font-weight: 400; border-collapse: collapse; cursor: default; max-width: 100%; box-sizing: border-box; border-spacing: 0px; empty-cells: show;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791174" src="../../../docs_assets/images/uKLnsbYJV_ZV9uO_z_mvNH03C70WlWk6rg.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: 628px; max-width: 100%; box-sizing: content-box;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791188" src="../../../docs_assets/images/c39JejHEeullqPe0qkeGN6M5-jXnPZV_Mw.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: auto; max-width: 100%; box-sizing: content-box;"/></span></td></tr></tbody></table>

 

  

  

  * Recalcular operación en el Libro de IVA: Tras la revisión de la fiscalidad de la versión 4.4.2100 a mayo de 2019 - Hotfix 13 se ha incluido una nueva funcionalidad denominada “Recalcular operación” disponible en el Libro de IVA (click derecho sobre la operación fiscal en el Libro de IVA), cuyo objetivo es recalcular la operación si la operación fiscal no es la correcta, por la actualización de las operaciones fiscales tras la revisión de la fiscalidad o porque por ejemplo cuando un usuario ha cambiado manualmente la operación fiscal.

  

  

<table style='border: medium; border-image: none; width: 750px; color: rgb(24, 50, 71); text-indent: 0px; font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif; font-size: 13px; font-weight: 400; border-collapse: collapse; cursor: default; max-width: 100%; box-sizing: border-box; border-spacing: 0px; empty-cells: show;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791185" src="../../../docs_assets/images/zq6VQlUYozS9XhbgmRIvcBpDCwOLKpnfqg.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: auto; max-width: 100%; box-sizing: content-box;"/></span></td></tr></tbody></table>