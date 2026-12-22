# ERP - Restricción y bloqueo de cuentas contables

Para bloquear y restringir las cuentas dentro de Ahora ERP disponemos de varias opciones, que se pueden realizar desde gestión de asientos y también desde periodos fiscales.

  

En la pantalla de gestión de Asientos, menú: “Procesos Contab”, podemos definir dos tipos de bloqueos/restricciones:

  

  

Restricción y bloqueo de cuentas contables desde "Gestión de Asientos"

  

  * Tipo 1: Cuentas Restringidas desde Gestión de Asientos

  

Una vez que nos hemos situado en la pantalla del formulario del “Gestión de Asientos”, accedemos a la barra de opciones superior “Procesos Contab.” y accedemos a la opción de “ __Cuentas Restringidas__ ”.

  

  

<table class="fr-no-borders" style='box-sizing: border-box; border-collapse: collapse; border-spacing: 0px; background-color: rgb(255, 255, 255); max-width: 100%; border: none; empty-cells: show; cursor: default; color: rgb(24, 50, 71); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 750px;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 333px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057641367" src="../../../../docs_assets/images/4rzNmtVo952tcfYOI39-zLhK5qusMgKVZQ.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 417px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"> <img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057640958" src="../../../../docs_assets/images/DeK_Tl4SH8gqeUePzLJE1E26xIIJYhfB4w.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; width: auto;"/></span></td></tr><tr style="box-sizing: border-box;"><td colspan="2" style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box; font-style: italic;"><span style="box-sizing: border-box; font-size: 12px;">Acceder a Cuentas Restringidas</span></em></span></div></td></tr></tbody></table>

 

  

Podremos definir qué cuentas quedan invisibles para qué empleado. Se puede definir la restricción a un grupo de cuentas: 4, 47, …poniendo simplemente el prefijo de la cuenta o directamente una subcuenta en concreto. Si un usuario tiene cuentas restringidas, no podrá ver aquellos asientos contables que contengan algún apunte contra la cuenta restringida o acceder al extracto contable de la misma.

  

Cuidado si restringimos cuentas de cierre de ejercicio (grupo 6, 7 y 129) y el usuario es el que hace el cierre del ejercicio. En cualquier momento podremos eliminar la restricción. El usuario podrá insertar facturas con la/as cuenta/as que tiene restringida/as, para no podrá obtener información de la misma/as.

  

En la base de datos esta información se almacena en la tabla Conta_Apuntes_Restricciones.

  

  

  

  * Tipo 2: Bloqueo de cuentas desde gestión de asientos

  

Una vez que nos hemos situado en la pantalla del formulario del “Gestión de Asientos”, accedemos a la barra de opciones superior “Procesos Contab.” y accedemos a la opción de “ __Bloqueo por Fecha__ ”

  
  

<table class="fr-no-borders" style='box-sizing: border-box; border-collapse: collapse; border-spacing: 0px; background-color: rgb(255, 255, 255); max-width: 100%; border: none; empty-cells: show; cursor: default; color: rgb(24, 50, 71); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 750px;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 375px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057643213" src="../../../../docs_assets/images/njKLi4vALfmp-3QA9D2WrbR5fuHwux-bMA.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 375px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057643377" src="../../../../docs_assets/images/hx1hEak7e8FahmE0UXC5_pGgrZswGIubEw.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: 335px;"/></span></td></tr><tr style="box-sizing: border-box;"><td colspan="2" style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box; font-style: italic;"><span style="box-sizing: border-box; font-size: 12px;">Acceder a Bloqueos por Fecha</span></em></span></div></td></tr></tbody></table>

 

  

  

Cuando se abre la pantalla de “ _Bloqueo por Fechas_ ”, primero filtramos si tenemos algunos bloqueos ya establecidos y podemos configurar más bloqueos.

  

Los bloqueos por fecha se puedes definir por distintos grupos de cuenta, es decir, desde una subcuenta o bloqueando todo un grupo de cuentas, por ejemplo, todas las cuentas del grupo 4, y con este bloqueo no podremos hacer ningún registro con ninguna de las cuentas/subcuentas del grupo 4.

  

Otro de los puntos a señalar es que debemos indicar la fecha inicio y fin del bloqueo de la cuenta/subcuenta. Podemos hacer tantos bloqueos que necesitemos.

  

  

  

  * Tipo 3: Gestión de cierres contables

  

En función de nuestra necesidad, podemos optar por cerrar el ejercicio contable, aunque no hemos hecho el cierre y apertura del mismo, de esta forma estamos controlado todo movimiento en un ejercicio predeterminado, pero con esta función ningún usuario podrá hacer ningún registro en el ejercicio que hemos cerrado.

  

<table class="fr-no-borders" style='box-sizing: border-box; border-collapse: collapse; border-spacing: 0px; background-color: rgb(255, 255, 255); max-width: 100%; border: none; empty-cells: show; cursor: default; color: rgb(24, 50, 71); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 750px;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 262px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057646240" src="../../../../docs_assets/images/EAEPMPzYwNLrenwvHacv5howcGTg-zoXyQ.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 488px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057646550" src="../../../../docs_assets/images/tMPX3gxi-fYN21dRzpbStgwL7BkHd_z0pg.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td></tr><tr style="box-sizing: border-box;"><td colspan="2" style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057646763" src="../../../../docs_assets/images/7RzhpleJKPhdLQFBRpcEewE_bIjZqO79GA.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td></tr><tr style="box-sizing: border-box;"><td colspan="2" style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box; font-style: italic;"><span style="box-sizing: border-box; font-size: 12px;">Gestión de cierres contables</span></em></span></div></td></tr></tbody></table>

 

  

  

Luego podemos abrir el ejercicio de nuevo, hacer las gestiones necesarias, hacer el cierre y apertura o volver a dejarlo en estado cerrado.

  

  

  

Restricción y bloqueo de cuentas contables desde "Gestión de Asientos":

  

También existe la opción de bloqueo de cuentas por periodos fiscales:

  

  * Nueva búsqueda – Objeto: Empresas – Ejercicios Contabilidad – 2019 Empresa XX – Periodos fiscales trimestrales - 2 - 1T - 1º Trimestre 2019 XX – Ver ventana nueva.  

  

Para bloquear las cuentas en un periodo fiscal tenemos que insertar las cuentas/subcuentas que queremos bloquear y luego cerramos el periodo fiscal ya que el bloqueo funciona una vez cerrado el periodo fiscal de bloqueo.

  

_  
_

 * NOTA: Si tenemos el bloqueo de cuentas por periodos fiscales que intervienen en el cierre del ejercicio no nos dejará hacer el cierre del ejercicio si el periodo fiscal (último trimestre y anual) asumen fecha cuando hacemos el cierre.

 *

  

  

<table class="fr-no-borders" style='box-sizing: border-box; border-collapse: collapse; border-spacing: 0px; background-color: rgb(255, 255, 255); max-width: 100%; border: none; empty-cells: show; cursor: default; color: rgb(24, 50, 71); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 750px;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 305px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057709973" src="../../../../docs_assets/images/2MjfDqrqgm2Vi6tTw9mNzhnEBtI1FQtfLw.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 445px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057710129" src="../../../../docs_assets/images/oosBrUE4BB4GJM12nvTknwIw037cGKu83A.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td></tr><tr style="box-sizing: border-box;"><td colspan="2" style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057710305" src="../../../../docs_assets/images/4SkgIXlgAyp65OyR-ZzrECubfRtmipObFA.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td></tr><tr style="box-sizing: border-box;"><td colspan="2" style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box; font-style: italic;"><span style="box-sizing: border-box; font-size: 12px;">Bloqueos de cuenta desde el periodo fiscal</span></em></span></div></td></tr></tbody></table>

 

  

  

También podemos acceder a la misma pantalla si abrimos la ficha del ejercicio contable en el cual querremos configurar el bloqueo de cuentas:

  

  

<table class="fr-no-borders" style='box-sizing: border-box; border-collapse: collapse; border-spacing: 0px; background-color: rgb(255, 255, 255); max-width: 100%; border: none; empty-cells: show; cursor: default; color: rgb(24, 50, 71); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: start; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-style: initial; text-decoration-color: initial; width: 750px;'><tbody style="box-sizing: border-box;"><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057710916" src="../../../../docs_assets/images/vCBXkA05Hxvp00qyb1Xn05gPiJJHaFaLaQ.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><hr style="box-sizing: content-box; border-width: 1px 0px 0px; border-top-style: solid; border-right-style: initial; border-bottom-style: initial; border-left-style: initial; border-top-color: rgb(238, 238, 238); border-right-color: initial; border-bottom-color: initial; border-left-color: initial; border-image: initial; height: 0px; margin-top: 20px; margin-bottom: 20px; clear: both; user-select: none; break-after: page;"/><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><span style="box-sizing: border-box; font-size: 12px;"><strong style="box-sizing: border-box; font-weight: 700;"><span style="box-sizing: border-box; color: rgb(26, 188, 156);">NOTA:</span></strong></span><em style="box-sizing: border-box; font-style: italic;"><span style="box-sizing: border-box; font-size: 12px;"> </span></em><span style="box-sizing: border-box; font-size: 12px;">Si nos fijamos, nos informa de bloqueos de cuentas ya configurados desde el periodo fiscal</span></span></div><hr style="box-sizing: content-box; border-width: 1px 0px 0px; border-top-style: solid; border-right-style: initial; border-bottom-style: initial; border-left-style: initial; border-top-color: rgb(238, 238, 238); border-right-color: initial; border-bottom-color: initial; border-left-color: initial; border-image: initial; height: 0px; margin-top: 20px; margin-bottom: 20px; clear: both; user-select: none; break-after: page;"/><p style="box-sizing: border-box; margin: 0px; font-size: 13px; line-height: 18px; word-break: normal; overflow-wrap: break-word;"><br style="box-sizing: border-box;"/></p></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043057711136" src="../../../../docs_assets/images/-xj2FjvhomWJw68nuL1hZsFLEL7Au6IzCQ.png" style="box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; max-width: 100%; position: relative; margin: 5px auto; display: block; float: none; width: auto;"/></span></td></tr><tr style="box-sizing: border-box;"><td style="box-sizing: border-box; padding: 4px; min-width: 5px; cursor: text; font-size: 13px; border: 1px none rgb(175, 175, 175); width: 750px;"><div style="box-sizing: border-box; word-break: normal; overflow-wrap: break-word; font-size: 13px; line-height: 18px; text-align: center;"><span style="box-sizing: border-box; font-family: Tahoma, Geneva, sans-serif;"><em style="box-sizing: border-box; font-style: italic;"><span style="box-sizing: border-box; font-size: 12px;">Abrir y cerrar periodo para hacer efectivo el bloqueo de cuentas</span></em></span></div></td></tr></tbody></table>

 

  

  

Si, por ejemplo, estamos ante una situación donde necesitamos seguir trabajando con modelos fiscales de un periodo fiscal determinado, pero queremos controlar registros en las cuentas de IVA disponemos de la funcionalidad de validación del modelo 303, pues una vez validado el modelo 303, aunque el periodo fiscal se encuentre en estado abierto no permitirá actualizar ninguna factura con IVA, porque tenemos el modelo 303 de este periodo fiscal en estado “Validado ”. Ante esta situación tan sólo podremos registrar facturas sin IVA.

____~~~~