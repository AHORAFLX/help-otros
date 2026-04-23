# TPV- Impresión con DevExpress

En la versión 5.0.0.52 se incluye la impresión por DevExpress de forma nativa en AHORA TPV. 

  

Con esta nueva forma de impresión se gana en velocidad y autonomía puesto que permite dar los pasos necesarios para desvincular la impresión de CrystalReports y la necesidad de instalación de AHORA Servicio para poder imprimir informes de tipo RPT.

  

En esta sección se explicará el funcionamiento normal de la impresión con DevExpress en Ahora TPV , la impresión de archivos REPX y los posibles errores con los que nos podemos encontrar al imprimir.  
TABLA DE CONTENIDOS

  * Requisitos previos
  * Impresión de .repx
  * Listados
  * Errores comunes
    * AHORA API no tiene acceso a las rutas de los informes
    * No está definida la ruta de los listados/ficheros

  

### Requisitos previos

  

Antes de poder realizar impresiones usando DevExpress, será necesario lo siguiente:

  * Instalar un AHORA API apuntando a la base de datos.
  * Al instalar, seleccionar "estructura directorios" o, después de instalar, modificar manualmente los parámetros PATHLISTADOS y PATHFICHEROS , para tener definidas y accesibles las rutas en las que se van a almacenar los archivos .repx y los ficheros pdf respectivamente.

### Impresión de .repx

El proceso de impresión de un .repx en la TPV sigue los siguientes pasos.

  1. La TPV realiza una petición de impresión a la API, adjuntando los parámetros necesarios para la ejecución del informe.
  2. Busca el informe en la ruta establecida en PATHLISTADOS, carga la configuración del informe y hace la sustitución de filtros y parámetros configurados en el informe de primer nivel.
  3. Se inicia el proceso degeneración del PDF momento en el queDevExpress realiza las peticiones necesarias a la base de datos para rellenar el informe.
  4. Una vez finalizado el proceso anterior la API retorna el PDF resultante, en este caso al método encargado de la impresión de TPV que inició la petición.
  5. El informe utiliza el mismo criterio que hasta ahora con los RPT, es decir se imprime por la impresora establecida en los listados de la caja.  

Para modificar aspectos de la impresión desde la TPV se pueden modificar desde el configurador de la caja, detallado en el[siguiente artículo](TPV%20-%20Listados-%20tickets%20y%20otros%20documentos.md).

  

### Listados

  

En la primera versión liberada de impresión por DevExpress se despliega el informe de impresión de albaranes de crédito, quedando el resto de reports pendientes de liberar. 

  

  

<table style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 50%; text-align: center; background-color: rgb(61, 142, 185);"><div style="text-align: center;"><strong dir="ltr">OBJETO</strong></div></td><td class="fr-thick" dir="ltr" style="width: 50%; background-color: rgb(61, 142, 185);"><div style="text-align: center;"><strong dir="ltr">LISTADO</strong></div></td></tr><tr><td dir="ltr" style="width: 50%;"><div style="text-align: center;"><span dir="ltr">Albarán</span></div></td><td dir="ltr" style="width: 50%;"><span dir="ltr">Clientes\Albaran Firmado.repx</span></td></tr><tr><td dir="ltr" style="width: 50%; text-align: center;">Caja_Cierre</td><td dir="ltr" style="width: 50%;">TPV\Cierre de Caja.repx<br/></td></tr><tr><td dir="ltr" style="width: 50%; text-align: center;">Caja_Cierre</td><td dir="ltr" style="width: 50%;">TPV\Consulta de Cierre.repx<br/></td></tr><tr><td dir="ltr" style="width: 50%; text-align: center;">Factura</td><td dir="ltr" style="width: 50%;">CLIENTES\Factura de Cliente (fusion).repx<br/></td></tr></tbody></table>

 

Si se desea utilizar dicho informe es necesario modificar la configuración del listado desde el mantenimiento de la caja para sustituir el valor existente por el correspondiente informe repx.

  

![](../../docs_assets/images/67pBUbU7GBWsQNh12EMReg8TH1_xNTymjg.png)  

  

### Errores comunes

### AHORA API no tiene acceso a las rutas de los informes  

Esto ocurre alno tener configurado debidamente el parámetro PATHFICHEROS. Puesto que la TPV no utilizaDevExpress directamente, el encargado de la generación del PDF es AHORA API la que genera y posteriormente sirve el PDF generado a la TPV para su impresión por la impresora definida en Cajas_Listados, por tanto, el módulo (API) debe de tener acceso de lectura y escritura a la ruta establecida en PATHFICHEROS.   
Por defecto, el usuario con el que se ejecuta la API no tiene permisos de acceso a recursos de red, por tanto es posible que requiera modificarse el mismo desde la herrami enta de servicios de Windows.  

### No está definida la ruta de los listados/ficheros  

Estos errores aparecen en la TPV al intentar imprimir un .repx sin tener el parámetroPATHFICHEROS y/o PATHLISTADOS configurado.

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 50.0000%;"><strong><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="154031423845" src="../../../docs_assets/images/4E7IDhsLKxGmFMxdTBnNKG4fcjmQ0I7_Xw.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; cursor: pointer; padding: 0px 1px; margin: 5px auto; display: block; float: none; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; white-space: normal;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: auto; text-align: center;'/></strong></td><td dir="ltr" style="width: 50.0000%;"><strong><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="154031423847" src="../../../docs_assets/images/JwrkD5LbK64Vd3o7QQRkbSOCVH3IF_yxyw.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; cursor: pointer; padding: 0px 1px; margin: 5px auto; display: block; float: none; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; white-space: normal;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: auto; text-align: center;'/></strong></td></tr></tbody></table>

###