# Utilidades para comprobar los importes del Modelo 303

A continuación facilitamos las herramientas que se pueden utilizar cuando estamos comprobando los resultados que figuran en las casillas del modelo 303 y queremos asegurarnos de su veracidad y que no hay ningún dato erróneo:

  

  

  * Consultas por BBDD:

  

```sql
Select * from AgTributaria_Operaciones_Fiscales \--> nos muestra todas operación fiscales y podemos revisar cual es su configuración.
```

Select * from AgTributaria_Modelos_Definiciones \--> donde obtendremos las distintas definiciones de los modelos que tenemos disponibles.

  

```sql
Select * from AgTributaria_operaciones_fiscales_casillas where IdDefinicion=31 order by CampoTabla \--> operaciones fiscales que se incluyen para el cálculo del modelo 303 por cada una de las casillas.
``` 

  

* Consultas externas de la AEAT

  

<https://www2.agenciatributaria.gob.es/soporteaeat/Formularios.nsf/Localizador> \--> Enlace externo de AEAT donde podemos realizar consultas para ver como deberíamos de registrar las facturas en función si se trata de bienes, de servicios, compra intracomunitaria, importación, etc.,. es decir, todo tipo de casuísticas que nos podemos encontrar en nuestro día a día y que el enlace nos permite disipar muchas dudas para su registro en Ahora ERP.

  

  

<https://www2.agenciatributaria.gob.es/wlpl/A303-PW19/index.zul?EDFI> \--> es el enlace que nos permite realizar una predeclaración con el documento txt del Modelo 303 para asegurarnos de la idoneidad de los datos y así evitar cualquier contratiempo en la presentación telemática del modelo 303.

  

  

  

  

* Comprobar de los importes de las casillas del Modelo 303:1. Ver Datos de la casilla del Modelo 303: Devuelve los registros de IVA que se incluyen en la casilla del modelo de comprobación (en este caso casilla7).

  

<table style='border: medium; border-image: none; width: 750px; color: rgb(24, 50, 71); text-indent: 0px; font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif; font-size: 13px; font-weight: 400; border-collapse: collapse; cursor: default; max-width: 100%; box-sizing: border-box; border-spacing: 0px; empty-cells: show;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175); width: 749px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><span style="box-sizing: border-box;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791776" src="../../../docs_assets/images/AaU9Es3GRmtrWyrQiGRp1t1Of8SEHWpL2w.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: auto; max-width: 100%; box-sizing: content-box;"/></span></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px solid rgb(175, 175, 175); width: 749px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><span style="box-sizing: border-box;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791785" src="../../../docs_assets/images/QuD4SIqP2dVjP7KjG7u0u0Uwe3ox6Dt3_g.png" style="border: 0px; border-image: none; width: auto; max-width: 100%; box-sizing: border-box;"/></span></span></td></tr></tbody></table>

 

  

  

2. Ver operaciones no incluidas: Muestra los registros de IVA que no se han incluido en el calculo del modelo 303, pero por su fecha de actualización del documento (factura) deberían estar incluidos. Por ejemplo, un caso correcto: "Ventas Exentas Nacionales".

<table style='border: medium; border-image: none; width: 750px; color: rgb(24, 50, 71); text-indent: 0px; font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif; font-size: 13px; font-weight: 400; border-collapse: collapse; cursor: default; max-width: 100%; box-sizing: border-box; border-spacing: 0px; empty-cells: show;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><span style="box-sizing: border-box;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791762" src="../../../docs_assets/images/JnfMTMIn8oJqR4jt6-vDxBslDhzvSzu1aw.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: 628px; max-width: 100%; box-sizing: content-box;"/></span></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><span style="box-sizing: border-box;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791781" src="../../../docs_assets/images/r7_THDMnU-SchmoR6EolczKHmCXjAyktJA.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: auto; max-width: 100%; box-sizing: content-box;"/></span></span></td></tr></tbody></table>

 

  

  

3. Recalcular operación en el Libro de IVA: Tras la revisión de la fiscalidad de la versión 4.4.2100 a mayo de 2019 - Hotfix 13 se ha incluido una nueva funcionalidad denominada “Recalcular operación” disponible en el Libro de IVA (click derecho sobre la operación fiscal en el Libro de IVA), cuyo objetivo es recalcular la operación si la operación fiscal no es la correcta, por la actualización de las operaciones fiscales tras la revisión de la fiscalidad o porque por ejemplo cuando un usuario ha cambiado manualmente la operación fiscal.

  

  

<table style='border: medium; border-image: none; width: 750px; color: rgb(24, 50, 71); text-indent: 0px; font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif; font-size: 13px; font-weight: 400; border-collapse: collapse; cursor: default; max-width: 100%; box-sizing: border-box; border-spacing: 0px; empty-cells: show;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><span style="box-sizing: border-box;"><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043076791786" src="../../../docs_assets/images/rggBN-1BuSXtT-8mZRqgOn5hBjb4P2Rsog.png" style="border: 1px solid rgb(204, 204, 204); border-image: none; width: auto; max-width: 100%; box-sizing: content-box;"/></span></span></td></tr></tbody></table>


Para revisar en detalle el funcionamiento de las operaciones fiscales y todas las posibilidades que ofrece el programa para nuestro día a día para luego generar el modelo fiscal 303, modelo que depende directamente de nuestra gestión con las operaciones fiscales, os facilitamos el enlace del artículo donde encontrareis todos los detalles del circuito:

Enlace:[Modelo 303 y operaciones fiscales](ERP - Modelo 303 y operaciones fiscales.md)