# QlikView - Como actualizar los cuadros de mando estándar

Existen dos cuadros de mando estándar desarrollados en QlikView.

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 50.0000%;"><span style='box-sizing: border-box; word-break: break-word; overflow-wrap: break-word; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-weight: 400; text-align: start; text-indent: 0px;'>Cuadro de mando financiero</span><span style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-weight: 400; text-align: start; text-indent: 0px;'> </span><br/><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043053070133" src="../../../docs_assets/images/GUW_X9X-1_6k8RL1CIIUgN7Cq3LWPcWhWg.png" style="width: 277px;" width="1188"/><br/><br/></td><td style="width: 50%; vertical-align: top;">Cuadro de mando de compras y ventas<br/><img class="fr-fic fr-dii" data-attachment="[object Object]" data-id="2043053070162" src="../../../docs_assets/images/c3vdrkFS8FsN8dLGSvI1VViN_8IKJlPYZQ.jpeg" style="width: 339px;" width="1538"/></td></tr></tbody></table>

 

Cuando se publica una actualización a través de las vías habituales (documentación de la versión o comunicado semanal), se deben realizar dos pasos para actualizar los cuadros de mando.

  

  

PASO 1 Actualización del entorno Qlik

  

Aunque se tenga instalado el programa QlikView, se puede actualizar su versión a través del ejecutable facilitado, siempre que se produce una actualización de la aplicación QlikView, desde fábrica se obtiene del partner portal la última release. 

  

Para actualizar el programa, hay que ejecutar el archivo QlikViewDesktop_x64Setup.exe que se encuentra en el directorio "Ejecutable Desktop" del pack de la descarga. 

 * NOTA:

Se puede instalar la apliación sin desinstalar la versión previa para no perder la licencia. En caso de desinstalación habría que introducir la licencia, para ello recomendamos que se tenga localizada.

 * PASO 2 Actualización de los cuadros estándar

  

Se sustituyen los cuadros estándar (copiar el directorio del proyecto completo donde tengamos el actual) y realizar la nueva cadena de conexión o copiar la existente. 

  

Si se trata del cuadro de mando financiero y se indica en las notas de la versión, también será necesario ejecutar el script "ScriptsAll_Con borrado previo.sql" que se encuentra en la carpeta SQL -> SCRIPTS dentro de la estructura del proyecto del cuadro de mando.  
![](../../../docs_assets/images/4GIgZMIzZkQl9Abq_oBmWlptvS5mOplnAA.png)

  

Este script se ha de ejecutar sobre la base de datos, contiene la estructura de tablas, procesos y funciones necesarios para la generación y carga de datos a través del cuadro de mando financiero desarrollado e QlikView.

  

 * NOTA:

En caso de haber personalizado los cuadros de mando en el cliente, deberemos realizar la misma personalización en las nuevas versiones de los cuadros estándar.

 *