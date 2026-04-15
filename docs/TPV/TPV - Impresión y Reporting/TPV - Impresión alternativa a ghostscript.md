# TPV - Impresión alternativa a ghostscript

En la versión 4.4.2400.76 se incluye un nuevo tipo de impresión como alternativa al uso de ghostscript. 

  

En algunos entornos de trabajo, especialmente en entornos virtualizados, la utilización de la herramienta externa ghostscript que es la encargada de mandar a imprimir los ficheros pdf's generados, ha dado algunos errores de ejecución por incompatibilidad de librerías o falta de permisos de ejecución. 

  

Cuando nos encontramos con estos errores, puesto que son complicados de trazar y subsanar, tenemos la opción de activar un método alternativo de impresión.

  

Activación previa a versión 4.4.2400.88

  

Este método se habilita manualmente en el fichero de configuración por usuario de la TPV. Para acceder a este fichero se puede utilizar un explorador de windows escribiendo en la barra de búsqueda la cadena %appdata%. Este es un comando de acceso directo a la carpeta AppData del usuario logueado en el sistema.

  

  

![](../../docs_assets/images/lENCad2hxLpbQg0eOPDvxp5Tg-z6P8RjtA.png)

  

Dentro de la carpeta AhoraTPV, editando el fichero config.json , se añadirá un nuevo nodo "TipoImpresion" : "1" para habilitar la impresión alternativa.

  

![](../../docs_assets/images/jSFHiptG7E3KLUBAatIbvOQrbPdue-3y6w.png)

  

Tras guardar el fichero de configuración y reiniciar la TPV, el método de impresión cambiará de la utilización de ghostscript a la utilización de SumatraPDF , sin necesidad de instalación en el equipo de ningún programa adicional.

  

Activación a partir de versión 4.4.2400.88

  

Desde la versión 4.4.2400.88 , se añade un nuevo mantenimiento en la ficha de configuración accesible desde la ventana de login de Ahora TPV.

  

De esta forma ya no es necesario editar manualmente el fichero de configuración

  

![](../../docs_assets/images/Qmj7ahToXhPSTRJPcdMVLtM-JNdnfvXhGw.png)

  

  

Diferencias entre métodos de impresión

  

La única diferencia reseñable, a nivel de usabilidad, entre ambos métodos es que ghostscript, en caso de no encontrar la impresora definida muestra la ventana de selección de impresora. Por el contrario, SumatraPDF dará un error controlado informando que se debe cambiar la impresora.

  

![](../../docs_assets/images/UTXMxpF2-YANH_Hlydcxvuuh-XAIwS6Neg.png)

  

Para errores en la impresión de HTML o modelos imprimibles (impresión de tickets) será necesario cambiarla en el mantenimiento de cajas accesible desde la ventana de login.

  

![](../../docs_assets/images/PLaaVzTTbrPQxux7JLl5yPfJPrZZZp2OXA.png)

  

Para errores de impresión por no encontrar la impresora en informes de tipo crystal reports se deberán cambiar las impresoras asociadas al listado desde el configurador de caja dentro de la TPV.

  

![](../../docs_assets/images/hLOJDEvin7aA_0EA8t7Pd5oXR6001KDS4Q.png)

  

Para otros errores se podrá consultar el visor de eventos.

  

![](../../docs_assets/images/80DD1mKn_uIMrQWqwc-1Yao7kdoU96GpYg.png)

  

Cambiando la selección de los tipos de errores en el selector superior a TPV Server.

  

![](../../docs_assets/images/QLCoojUMFlnmqLtA8mdahg_qR48pp9qSyA.png)