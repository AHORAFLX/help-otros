# TPV - Caso práctico 3: Botón en línea de ticket que muestra datos adicionales del artículo

En este caso veremos la posibilidad de incluir un botón en la línea de ticket que mostrará una ventana con datos adicionales del artículo. Este botón únicamente aparecerá si hay datos adicionales. En este caso práctico veremos el orden de personalización y aspectos generales de la misma, para una personalización pormenorizada está: [Caso práctico 1: Solicitud de código postal antes del cobro.](TPV%20-%20Caso%20práctico%201-%20Solicitud%20de%20código%20postal%20antes%20del%20cobro.md)

  

En primer lugar, crearemos la ventana que contiene el campo adicional que queremos añadir: para ello vamos al la edición de Modelos del menú superior derecha del personalizador. Desplegamos Datos del modelo y configuramos la ventana de la siguiente manera: 

  

![](../../docs_assets/images/FSyJZfz48K2uM7Aq85lbKzZevYtf2x_TvQ.png)

  

Pasamos a configurar los elementos de la ventana añadiendo 1 frame flotante y 3 secciones. Para ver una creación paso a paso de la estructura de ventana consultar: [Caso práctico 1: Solicitud de código postal antes del cobro.](TPV%20-%20Caso%20práctico%201-%20Solicitud%20de%20código%20postal%20antes%20del%20cobro.md)

  

Una vez creadas las 3 secciones con la cabecera correspondiente seleccionamos la segunda sección y añadimos un input que contendrá las observaciones del artículo: Componentes - > Componentes -> input. Le damos el estilo que queramos y en el apartado Parametría lo configuramos de la siguiente forma: 

  

![](../../docs_assets/images/pvN3bx_xcKN2A4DDiALUNVjlVkd55ZUrnw.png)

  

  

![](../../docs_assets/images/WEEirQdSXGulhy2psO0H44WMn1mSr7XuWA.png)

  

  

Por último, necesitaremos configurar la botonera de la ventana. Para un caso más detallado de cómo crear una botonera este enlace: [Caso práctico 1: Solicitud de código postal antes del cobro.](TPV%20-%20Caso%20práctico%201-%20Solicitud%20de%20código%20postal%20antes%20del%20cobro.md)

  

Una vez configurada la ventana vamos a crear un subproceso y un proceso para asociarla al menú de la línea del ticket.

Primeramente crearemos el Subprocesoentrando en el menú superior derecha de la aplicacióny seleccionando la opción subprocesos.

  

![](../../docs_assets/images/r2-Px1Bhe_MYIIrSYCqOrAR8qDiTFZQy-A.png)

  

Configuramos el subproceso de la forma que está definido en la captura de arriba, indicando en 'Modelo' el nombre del modelo que hemos creado anteriormente.

  

  

Cuando tengamos creado el subproceso creamos un proceso con la siguiente configuración para asociar el subproceso, que encontramos en la clasificación 'Vista personalizador', de la ventana al nuevo proceso:

  

![](../../docs_assets/images/jvUijbBY01neOphVTy9mmELEq59d4fnyaw.png)

  

Para mostrar o no el botón de información adicional necesitamos, desde el botón Condiciones, añadir las necesarias para que muestre el modelo que hemos creado:

  

![](../../docs_assets/images/7qYu5NAo_88nvafkxI0CqgFV9BCn-55ncw.png)

  

  

Esta condición se cumplirá únicamente cuando cuando existan observaciones en la línea del ticket.

  

Después, hay que asignar el proceso al menú de la línea del ticket de la siguiente manera en el apartado configuración de menú del menú superior derecha :

  

Editamos el menú de la línea de ticket :

  

![](../../docs_assets/images/zZ7-8QYTzfgRVHlXeZIoTTzwACZU-0DTGg.png)

  

y arrastramos el proceso que hemos creado "Proceso observaciones " al panel de Componentes del menú. Al guardar, nos creará el menú pers.

  

![](../../docs_assets/images/RqYTRhJXVPEPCnMVIm-n1HHXyagDpL7qjQ.png)

  

Para que podamos utilizar el campo Observaciones y la vista necesitamos ejecutar las siguientes inserciones en SQL y reiniciar el servicio de la API:

  

    
    

```sql
insert into api_list (objectName,filterRequired,createHelp) VALUES('vTPV_Tickets_Lineas',0,1)
```

    insert into api_list_column (objectName, ObjectColumn) values('vTPV_Tickets_Lineas','Observaciones')

  

Con esto, ya tendríamos creado el botón en la línea del ticket que se muestra o no en función de si tiene observaciones.