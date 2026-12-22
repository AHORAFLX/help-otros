# Albaranes - Datos de transporte

RESUMEN GENERAL

Los datos de transporte sirven para reflejar información referida al porte (generalmente propio) de ese albarán. Está relacionado con las listas de precios de transporte aunque no tienen porqué ser utilizadas (depende del caso), puesto que también se puede indicar importe manualmente. Ese importe, en caso de asociarse sobre un albarán de venta posteriormente se incluirá en la factura generada de ese albarán como un Cargo adicional de tipo Porte con el objetivo de repercutirlo al cliente.

  

<table style="box-sizing: border-box; max-width: 100%; border-collapse: collapse; border-spacing: 0px; cursor: default; border: none; width: 656.875px;"><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; cursor: text; font-size: 13px; padding: 4px; border: 1px solid rgb(175, 175, 175); width: 183.609px;"><div class="image-container" style="box-sizing: border-box; font-size: 13px; line-height: 18px; margin-bottom: 0px; margin-left: 0px; word-break: normal; overflow-wrap: break-word;"><a class="image-enlarge-link" href="https://s3.amazonaws.com/cdn.freshdesk.com/data/helpdesk/attachments/production/2043277554332/original/QXWgv4qMrPY2NE_S11qf3Nfk_BoVlAu5uQ.png?1636965959" style="box-sizing: border-box; color: rgb(41, 171, 226); font-weight: bold;" target="_blank"><img class="fr-fic fr-fil fr-dib lightbox-image" data-attachment="[object Object]" data-id="2043290895253" src="../../../../docs_assets/images/7yaI2gXtLmWdDWOiwmCJka2d-QAwawPn2w.png" style='box-sizing: border-box; max-width: 100%; border: 0px; margin-bottom: 5px; margin-left: 0px; display: block; cursor: pointer; padding: 0px 1px; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-weight: 400; text-indent: 0px; width: auto; height: 264.053px;'/></a></div></td><td dir="ltr" style="box-sizing: border-box; cursor: text; font-size: 13px; padding: 4px; border: 1px solid rgb(175, 175, 175); width: 472.266px;"><div class="image-container" style="box-sizing: border-box; font-size: 13px; line-height: 18px; margin-bottom: 0px; margin-left: 0px; word-break: normal; overflow-wrap: break-word;"><a class="image-enlarge-link" href="https://s3.amazonaws.com/cdn.freshdesk.com/data/helpdesk/attachments/production/2043277554627/original/UxyRjF98L1QVV8Ulpx2eHHR4qJpEfpAe8g.png?1636966011" style="box-sizing: border-box; color: rgb(41, 171, 226); font-weight: bold;" target="_blank"><img class="fr-fic fr-fil fr-dib lightbox-image" data-attachment="[object Object]" data-id="2043290895259" src="../../../../docs_assets/images/aNwbDQD1-zXEE7cqATyneXUf_CjYz0Pigw.png" style="box-sizing: border-box; max-width: 100%; border: 0px; margin-bottom: 5px; margin-left: 0px; display: block; width: auto; height: 361.677px;"/></a></div> </td></tr></tbody></table>

 

  

  

DATOS DE TRANSPORTE

  

El formulario de datos de transporte se puede dividir en dos secciones principales: los datos específicos del porte que incluyen aquellos datos que podrían determinar su importe (1); y los datos que se emplean en aquellos casos donde hace falta reflejar la naturaleza de la transacción, régimen estadístico, etc… que entre otras cosas habitualmente se emplean para informes de Intrastat (2).

  

![](../../../../docs_assets/images/2nSH32TwhRXtq6R7YXd9O6b8JSrFG-Cx8Q.png)

  

Centrándonos en los datos específicos del porte, de arriba abajo es posible indicar datos como:

  * _Fecha Prevista, Fecha Inicio, y Fecha de Fin_ : fechas informativas para el transporte.
  * _Vehículo, Tipo de Vehículo, Matrícula y Matrícula del Remolque_ : la selección del vehículo implica que se rellenarán con sus datos su tipo, su matrícula y la del remolque en caso de haber sido informados en la ficha del vehículo. No obstante la matrícula y la del remolque se pueden indicar manualmente.
  * _Conductor, Nombre, Apellidos y NIF_ : la selección del conductor normalmente rellenará los tres datos siguientes en caso de que estén informados en la ficha del empleado.
  * _Transportista_ : aquí se podrán seleccionar proveedores en cuya ficha se haya establecido “Transportista” en el campo Filtro.
  * _Urgencia del transporte_ : se podrá elegir una de las definidas en el mantenimiento de urgencias accesible desde el menú Opciones de cualquier lista de Precios Transportes.
  * _Precio del Transporte_ : aquí se puede seleccionar una tarifa de entre las existentes. Si se ha establecido un transportista, sólo se podrán elegir listas asociadas a ese transportista.
  * _Importe_ : aquí aparecerá el importe calculado al seleccionar una tarifa, siempre y cuando se cumplan las condiciones marcadas en la tarifa. No obstante, también se puede indicar manualmente el importe.
  * _Pesos Tara, Bruto y Neto, Número de Bultos_ : datos relativos a la mercancía asociada al documento desde el que se generó el Albarán de Transporte. Estos datos también pueden determinar el precio del transporte, en función de cómo esté definida la tarifa empleada.

  

Los vehículos se dan de alta sobre la colección Vehículos que quizá no esté activa, pero se puede activar desde el Admon (son artículos máquina de tipo Vehículo).

  

![](../../../../docs_assets/images/3Frxw6m-RCVfvgg4ZV_LuCzcvmzhy9W7Nw.png)

Los conductores son empleados que en su ficha se ha establecido el tipo Conductor 

  

![](../../../../docs_assets/images/000ZjljuPH4ScsnMZENWkeflpYvCy4GMRQ.png)

  

Los transportistas son proveedores que se dan de alta y en su casilla Filtro se indica Transportista. 

  

![](../../../../docs_assets/images/j5TQITYjCNJeEx8GwbjyA3LJXjJoU_qiMw.png)

  

Sigue a Precios de Transporte -->