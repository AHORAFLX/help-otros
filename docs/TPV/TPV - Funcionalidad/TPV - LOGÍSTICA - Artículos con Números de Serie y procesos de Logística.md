# TPV - LOGÍSTICA - Artículos con Números de Serie y procesos de Logística

Desde la versión 4.4.2200.37 está disponible la funcionalidad de operar con números de serie en los procesos de logística.

  

Antes de empezar a trabajar con los procesos de logística, es necesario disponer de la siguiente configuración:

  * Activación del parámetro TPV_ACTIVAR_TRASPASOS(consultar el siguiente [artículo](../TPV%20-%20Configuración%20y%20parámetros/TPV%20-%20Parámetros%20-%20Activación%20de%20Compras%20y%20Logística.md) para obtener mas información)
  * Disponer de mas de una caja configurada
  * Configurar mas de un almacén para poder realizar envíos. El almacén se asocia a la caja, no obstante pueden existir almacenes no asociados a la caja a los que se puede enviar y solicitar material. Si no están asociados a la caja la gestión se realiza desde AHORA ERP.
  * El almacén debe poder gestionar números de serie.
  * Configurar la base de datos para trabajar con artículos que gestionen números de serie únicamente con generación de números de serieautomáticos.
  * Tener dado de alta como mínimo un artículo que gestione números de serie, el alta de artículos se realiza desde AHORA ERP.
  * Realizar una compra para disponer de stock con los artículos que gestionen números de serie. La compra se puede realizar desde AHORA ERP o AHORA TPV.

  

A continuación se explica un circuito completo con artículos que gestionen números de serie en; Envíos, Recepción y Solicitudes de recepción, no obstante en el artículo[TPV - MENÚ LOGÍSTICA - Operativa de Logística](TPV%20-%20MENÚ%20LOGÍSTICA%20-%20Operativa%20de%20Logística.md) se explica por completo el circuito que permite realizar envíos, recepciones y solicitudes de recepción.

  

Envíos

  

Para completar un envío se debe seguir el siguiente circuito; Generar - > Guardar -> Cargar -> Validar -> Actualizar.

  

Desde el menú Logística de la aplicación se pulsa sobre la opción 'Generar ' para dar de alta un nuevo envío.

![](../../docs_assets/images/VHOzDpiKEUkvVqls6JYh9ez1FpZoYEWz4w.png)  

  

A continuación se abre la ventana de búsqueda de almacenes. Selecciona aquel al que vamos a realizar el envío.

  

![](../../docs_assets/images/yPsEPjiTOg4G_hmvJKBxpMwDgRo3A6SyoQ.png)

  

Tras ésta acción, se generará un nuevo envío y se pueden ir añadiendo líneas igual que en un ticket de venta o compra.

  

El envío se puede diferenciar en la lista de tickets como Envío (1) , con una cabecera distinta a la habitual en los tickets de venta (2) , si la resolución de la pantalla es baja o existen muchas líneas, aparece una barra de desplazamiento (scroll) utilizaremos la barra de desplazamiento para ver todas las líneas (3).  

![](../../docs_assets/images/IUdQhyHeB7u3xJ-ri7Hud5Sn_KcagqkcVQ.png)

  

NOTA:_En un envío pueden añadirse una o mas líneas, de cualquier tipo de artículo._

  

Para escoger un artículo que gestione números de serie, se puede realizar la búsqueda de diferentes formas:

  * A través del campo código de barras(1) y (2)-> Se puede buscar por código de barras, número de serie (interno o de proveedor) o IdArticulo.

  

![](../../docs_assets/images/YOVYJTgDHfV7gcDcKCGdWzveagRyp8TcLg.png)

  

Al buscar por un número de serie desde este campo y pulsar "intro" el número se añade a la pantalla de inserción, en primer lugar aparece el número de serie del proveedor y separado por el carácter "/" se visualiza el número de serie interno. 

Si no existe número de serie de proveedor asignado, saldrá únicamente el número de serie interno. 

 * _NOTA:_ El campo cantidad queda bloqueado y no es editable.

 *

![](../../docs_assets/images/403YJixdxEBbvaMEJ_0Jb6VMfhhU8SpFGA.png)

  

Aunque se haya indicado cantidad 1, al desplegar el combo de Números de serie se puede continuar añadiendo si se va seleccionando en el mismo desplegable. El campo cantidad va aumentando a medida que se van añadiendo números de serie. Mientras se van añadiendo series, la pantalla de inserción se va adaptando y variando el tamaño de la misma

  

![](../../docs_assets/images/JSzTj9q53Eq_G772UIlVwsdoqYMUtovGzQ.png)

  

El campo desplegable también es un buscador con lo cual si el número de serie a introducir no aparece en la lista del desplegable, se puede escribir en el mismo y así localizarlo para su introducción.

  

![](../../docs_assets/images/e7FC2X85QVmpiSyhfIr-5irCNG3EvUm6VQ.png)

  

Para eliminar un número de serie introducido, basta con pulsar sobre la X del número de serie que aparece en la lista y este queda eliminado de la línea. Para finalizar e insertar la línea, se pulsa el botón "Insertar".

  

![](../../docs_assets/images/JLnqaWCp_i30VcjmnK6Eo8W3eIk9khVL5Q.png)

  

  * A través del campo IdArticulo - > Se puede buscar IdArticulo, en este caso se abre la pantalla de inserción y se presenta el combo de búsqueda de números de serie desplegado para ir añadiendo las series asociadas a ese IdArticulo.

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 28.6212%;"><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043120052016" src="../../../docs_assets/images/ddJfRjrh4hBhwat7eRq6hjUdAgixa-NTyQ.png" style='box-sizing: border-box; border: 0px; vertical-align: top; max-width: 100%; position: relative; cursor: pointer; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-style: initial; text-decoration-color: initial; width: auto;'/></td><td style="width: 71.2395%;"><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043120052085" src="../../../docs_assets/images/ZQNOmVe7MjwUga0jpshBtCrNpKp75lKL8A.png" style='box-sizing: border-box; border: 0px; vertical-align: top; max-width: 100%; position: relative; cursor: pointer; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-style: initial; text-decoration-color: initial; width: auto;'/></td></tr></tbody></table>

 

  

  * Por descripción de artículo desde la línea de búsqueda ->Escribiendo la descripción o parte de ella y añadiendo la cantidad a introducir.

![](../../docs_assets/images/ufsInsuJlt--wBMI6PFxwkpeJvFuR-xhdw.png)

  

Esta forma de buscar abre la pantalla de inserción donde ya aparece la cantidad introducida y el combo de búsqueda desplegado para introducir números de serie. Aunque se hayan indicado 5, es posible seleccionar mas números de serie e ir introduciendolos.

  

![](../../docs_assets/images/cWGhl2VZ791tfuxzbEUbr8rtaIaP-4rT8w.png)  

  * Desde el botón Buscar -> Seleccionando el artículo desde el buscador.

  

Mientras se están añadiendo las series si el usuario repite una ya introducida, el sistema detecta que ya está añadida e informa a través de notificación pero no la quitará del combo hasta que no se inserte en el envío.

  

![](../../docs_assets/images/qTSI4Chn93_Dypj6YPefTKs0xUXgB0JGWw.png)  

  

Una vez añadidas todas las líneas en el envío, se abre el menú y se pulsa guardar. El envío desaparece de la pantalla principal y queda guardado como albarán de envío.

  

![](../../docs_assets/images/_dfEvgFC4H-LqC0eFC5HxFqd03vmq2Yiaw.png)

  

Al guardar el envío, la aplicación confirma el guardado con una notificación en la parta inferior derecha. Al pulsar sobre la misma se puede ver todo el contenido del mensaje en la parte central de la aplicación.

  

![](../../docs_assets/images/7P8ySQ3oSVpLLCdKNkb9lMtYyZZ6blnMWw.png)

  

Para continuar con el proceso, es necesario cargar el envío. Desde el menú Logística pulsar sobre el botón cargar.

  

![](../../docs_assets/images/FCkFaI2U21h83oDYbBNMv9_yrNGOAF60ag.png)

  

Se abre el buscador de envíos pendientes y se puede seleccionar el envío de la lista.

  

![](../../docs_assets/images/0M0PY5h53CiehOyWzCukK6BMvq2HIY5w_g.png)

  

El envío se carga en la pantalla principal, desde donde se puede editar la cabecera (1), eliminar de la lista, editar las líneas o eliminar líneas (2) o incluso ampliar, en caso de realizar cualquier modificación, es necesario volver a guardar el envío desde la opción guardar del menú de la aplicación.

  

![](../../docs_assets/images/INDR41fD0S-EZaBZMh2kCtKaBnj30U16Bg.png)

 * NOTA: Para eliminar un envío definitivamente se debe realizar desde AHORA ERP.

 *

Después de modificar el envío o verificar el mismo, se procede Validar, para ello se accede al menú Logística-> Envíos y se pulsa Validar.

![](../../docs_assets/images/mKucT5DdMq_ry-Wb9xAtFpE-aUvtUzujhA.png)

  

El envío queda validado y pendiente de actualizar, una notificación informa de que se ha validado el albarán de envío.

![](../../docs_assets/images/Ec8_66koFRxeJwl20ts7tFjDbrlf7BMIaA.png)

  

Si por algún motivo se han de hacer cambios en el envío o se quiere anular la validación del mismo, es posible accediendo al menú - > Logística-> Envío y pulsar Desvalidar.

  

![](../../docs_assets/images/KdLqsLb2X_djSk9Bh_u49sVO1XHQ0hK-pQ.png)  

Para finalizar el proceso de envío por último es necesario actualizar el estado del envío. Se acc ede al menú -> Logística-> Envío y pulsar Actualizar.

  

![](../../docs_assets/images/PQuqCun1eLweAAkQijh35vyp8RKXCqf-0A.png)

  

La aplicación responde con una notificación confirmando la actualización y el envío desaparece de la pantalla. 

  

![](../../docs_assets/images/ylQSqiDaCEH2nWm-5wAUR8EXumxJ2Ry30Q.png)

 * NOTA:_Si se necesita consultar algún envío ya actualizado es necesario realizarlo desde_ _AHORA ERP._

 * Recepciones

  

Para continuar en AHORA TPV  con el proceso logístico de traspaso de material de una tienda a otra tienda o almacén, la tienda destino debe consultar sus recepciones.

  

Para ello se accede al menú Logística -> Recepciones y pulsar el botón "Cargar".

  

![](../../docs_assets/images/zZg8jhCdICYzEs1K4klr9wgXavj-C2n2tA.png)  

Esta acción abre el buscador de recepciones pendientes donde se selecciona la recepción. 

  

![](../../docs_assets/images/NPDKG1Is8e629PbRQkYTdcCHd1oX_506GA.png)

La recepción queda cargada en la pantalla principal, se puede identificar en la lista de tickets con el Nombre de recepción y un color diferente al de los tickets de venta, compra o envío (1).

  

![](../../docs_assets/images/7ZMrtvCQjjGTN4Ax_hQxye85kf78xd8RAQ.png)

 * NOTA: _De momento es posible editar la recepción mediante la edición de cabecera o de las líneas e incluso eliminar líneas. Está previsto eliminar esta opción y solo poder visualizar las recepciones._

 * Solicitud de recepción

  

Para solicitar el traspaso de artículos desde otra tienda seguiremos un proceso similar al proceso de envío; Solicitar -> Guardar-> Cargar -> Validar/Desvalidar.

![](../../docs_assets/images/dN1MFQNyqIhFZHnHWrELCIO9pGbAjPVKWw.png)

  

Al pulsar solicitar se abre el buscador de almacenes

  

![](../../docs_assets/images/j6sAE1TimmUsBSKHL59U9oGeUWy09GOOSA.png)

  

Tras seleccionar el almacén, se de alta una nueva solicitud de recepción, en la pantalla principal de la aplicación, se añaden las líneas igual que en los tickets de ventas, compras y envíos.

El comportamiento en la solicitud de recepción cuando se utiliza un artículo que gestiona números de serie es el mismo que en el resto de procesos como por ejemplo el proceso de envío que se explica en secciones anteriores.

  

![](../../docs_assets/images/_UpwrYvzct_YiZ5e0ijK3WI70JTTLts3fQ.png)