# TPV - CAJA - Apertura - Modificar saldo de apertura

Desde la versión 4.4.2400.60 es posible modificar el importe del saldo de apertura de la caja. Si un usuario/empleado cuenta el dinero del cajón y no le coincide con lo que visualiza en la pantalla de apertura, puede modificarlo. 

  

El saldo de apertura coincidirá con el importe del último cierre de caja. Si tenemos activada la opción permitir arqueo ciego, el saldo de la caja siempre será 0,00 €. Esta novedad implementada permite poder indicar el importe de la caja lo cual provocará un movimiento de entrada (si ponemos más dinero que el que tiene la caja) o un movimiento de salida (si indicamos menos dinero de lo que tiene la caja). 

  

Para utilizar esta nueva funcionalidad es necesario activar el parámetro Permitir modificar saldo de apertura desde el configurador de entorno de AHORA TPV.

![](../../docs_assets/images/2NeDW-EVjJt7mmis6mZ8UkTVknqsM7iItA.png)

NOTA: si no sabes como utilizar el configurador de entorno, puedes consultar el siguiente artículo.

  * [TPV - Menú de configuración - Configurar entorno](../TPV%20-%20Configuración%20y%20parámetros/TPV%20-%20Menú%20de%20configuración%20-%20Configurar%20entorno.md)

  

Una vez hemos activado el parámetro y reiniciado la aplicación AHORA TPV, podemos proceder a realizar la apertura de caja. Consulta el siguiente artículo si quieres aprender a realizar una apertura.

  * [TPV - CAJA - Apertura](TPV%20-%20CAJA%20-%20Apertura.md)

  

CASOS DE USO1º Apertura inicial con saldo de 0,00€ indicando un importe superior.

En el siguiente ejemplo es la primera vez que abrimos la caja, el saldo es de 0.00 € y no existen movimientos de entrada o salida.

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 50.0000%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043377389838" src="../../../docs_assets/images/aA4jPmOskNG93Sae76WHt9nngXnfCLMM-g.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; cursor: pointer; padding: 0px 1px; margin: 5px auto; display: block; float: none; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 466px;'/></td><td style="width: 50.0000%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043377390003" src="../../../docs_assets/images/BoeHa36W0UybvvhhNVxdMtLbnMgQ28bLxw.png" style="width: 345px;"/></td></tr></tbody></table>

 

  

El empleado ha contado el dinero que tiene en el cajón de monedas/billetes y tiene 100€, los cuales va a informar como saldo de apertura.

![](../../docs_assets/images/_xGbMKHpCQJm6j4hQvluTaCgqrKdhZKflw.png)

  

Verificamos en la consulta de movimientos que se ha producido una entrada de 100€.

  

![](../../docs_assets/images/3gK8VpqGbTiiQMOmpNRSDi7YxI11aP4V9A.png)  

Se realizan ventas y se procede al cierre de caja. en la ventana de cierre previa al balance, observamos que el saldo de apertura es de 100€ según se ha indicado al iniciar la apertura de caja.

  

![](../../docs_assets/images/e5UQ7NBY89qc8euf-SpSLfz0kp6XFvnzcQ.png)

  

Se pulsa bloquear y siguiente para acceder al cierre, realizar arqueo y confirmar el mismo.

  

2º Apertura con saldo de 100,00€ e indicando un saldo de apertura inferior.

  

En el siguiente ejemplo abrimos la caja, el saldo es de 100.00 € y el empleado cuenta el cajón y calcula que tiene 50€ en monedas/billetes.

Se procede a realizar la apertura y a editar el campo de saldo de apertura

  

![](../../docs_assets/images/YH6FfSGrE_71bKQOROPcxUp0E9tptS0Fcg.png)

  

Introduce la cantidad contada de 50€ y pulsa abrir caja.

  

![](../../docs_assets/images/H7vKoxR6eYmLkgP-vniOXUnUas2KNdjDxQ.png)

  

Al comprobar los movimientos desde la consulta se observa que se ha producido un movimiento de salida.

![](../../docs_assets/images/h8hbmJQARynBFQICzZmWzTWzGEEm8RN9ig.png)