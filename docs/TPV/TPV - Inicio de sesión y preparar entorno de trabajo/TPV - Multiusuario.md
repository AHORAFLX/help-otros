# TPV - Multiusuario

En AHORA TPV es posible cambiar rápido de usuario y solicitar usuario para ciertas operaciones. El presente documento abarca el uso de la gestión multiusuario a partir de la versión 4.4.2400.100. 

En versiones anteriores no existía el concepto de Multilogin Vendedor , quedando como única opción el multilogin con usuarios licenciados, el cuál se habilitaba con la opción "Modificar empleado"

Las diferentes opciones de configuración se pueden habilitar desde el configurador de la caja accesible como usuario administrador dentro de la TPV.

![](../../docs_assets/images/qxoBdDuNnCUoVkbBb3FD4op16DbcdfH-Xw.png)

Ambos checks sirven para permitir el cambio de usuario y poder realizar uncambio rápido sin necesidad de salir de la aplicación, pero a partir de ahí, cada uno tiene un funcionamiento diferente.

TABLA DE CONTENIDOS

  * Modificar empleado
  * Multilogin vendedor

 * IMPORTANTE:

Es necesario que los usuarios se encuentren dados de alta en la empresa, un usuario se entiende por un empleado de la empresa que tiene acceso a la TPV bajo su nombre y apellidos

 *

#### Modificar empleado

Activar el check "Modificar empleado" y guardar los cambios, a continuación, inicia sesión en AHORA TPV, en caso de querer realizar un cambio rápido sin necesidad de salir de la aplicación, pulsa sobre el botón de perfil de usuario y se despliega la opción de cambio de usuario.

  

![](../../docs_assets/images/7Slv5yapyCv9O1CUXB1PnLtDU9gv54rQ7g.png)

 * NOTA:

Si el check indicado no se ha activado, al pulsar sobre este botón no se despliega la opción de cambio rápido.

 *

Selecciona la opción de nuevo usuario, sale una ventana para iniciar sesión, aquí se introducirán los datos del nuevo usuario.

![](../../docs_assets/images/HdMa1AUMT-zjKhIDDkgzftcUHMUcOJHaIA.png)  

Después de haber iniciado sesión indicando usuario y contraseña, el usuario anterior aparecerá en el desplegable de opción de cambio de usuario, junto a cualquier otro usuario que haya iniciado sesión de la misma forma.

  

![](../../docs_assets/images/NiHW04unkwBif8bmZ1ciuL6SRS0mmUYhHw.png)

Con un usuario en la lista, al pulsarlo, se levantará la ventana del login, con el usuario ya escrito, y no editable.

  

Si se cierra sesión con el botón de la esquina superior derecha, con otro usuario aparte con el que no se haya cerrado sesión, se abrirá la siguiente ventana, que obliga a, iniciar sesión con cualquier otro usuario ya logueado, o iniciar sesión con un usuario nuevo. Si es el único usuario que queda, se devolverá al login principal.

  

![](../../docs_assets/images/PzNqLtW2R8p77qeppHXbl5iN2p2trOKZhw.png)

 * NOTA:

La petición de login al cambiar de usuario y cerrar sesión es necesaria para respetar la ley antifraude y evitar problemas de uso y acceso a datos por los diferentes usuarios.

 *

#### Multilogin vendedor

Si se modifica el check de "Multilogin vendedor", se devolverá a la ventana de login, obligando a iniciar sesión desde cero.

La principal diferencia entre "Multilogin vendedor" y "Modificar empleado", es, que la primera, sólo hace uso de la licencia de un solo usuario, que normalmente será el introducido en el login inicial. A partir de ahí, cualquier login que se haga dentro de la TPV , como norma general, se podrá realizar independientemente de la cantidad de usuarios de TPV presentes en la licencia.

Con esto, también se modifica el comportamiento del "aplicar seguridad" de los procesos, mencionado en el [artículo](../TPV%20-%20Personalizador/TPV%20-%20Aplicar%20seguridad.md)

En este modo, siempre debe haber un usuario "principal", que es el que debe tener licencia, y se diferenciará en todo momento porque el icono será diferente al resto.

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td class="fr-highlighted" dir="ltr" style="width: 50.0000%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043450068014" src="../../../docs_assets/images/qk6KhCOVCLaEkCftRMMvY0nVClXvQc5o5w.png" style='box-sizing: border-box; border: 0px; vertical-align: top; max-width: 100%; position: relative; cursor: pointer; padding: 0px 1px; margin: 5px auto; display: block; float: none; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; white-space: normal;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; text-align: center; width: auto;'/></td><td dir="ltr" style="width: 50.0000%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043450068000" src="../../../docs_assets/images/D0EibWwBtiOqd74IfU9ktPq_Up8frwwlyg.png" style='box-sizing: border-box; border: 0px; vertical-align: top; max-width: 100%; position: relative; cursor: pointer; padding: 0px 1px; margin: 5px auto; display: block; float: none; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; white-space: normal;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; text-align: center; width: auto;'/></td></tr></tbody></table>

 

  

Al igual que el check "Modificar empleado", esta opción permite desplegar la opción de cambio de usuario.

  

![](../../docs_assets/images/lWfjYtsxGIbZ80kyl_Hie6UNRcnbAdKnmw.png)

Selecciona la opción de nuevo usuario, sale una ventana para iniciar sesión, aquí se introducirán los datos del nuevo usuario.

  

![](../../docs_assets/images/ZCCkoMlXNOj4OpTg98Fbdqtz3lQKcMilvQ.png)

  

Se permite iniciar sesión con el mismo usuario en diferentes equipos, siempre y cuando este sea el principal como máximo en uno de ellos. Si se intenta iniciar sesión como principal en dos equipos, el que estuviese iniciado sesión antes, perderá la conexión.

  

Si se pierde la conexión del empleado principal, o se cierra sesión con el, saldrá la ventana, que obliga a iniciar sesión, y servirá para definir el nuevo usuario principal.

  

![](../../docs_assets/images/_8IdYSpcLfqOrtMB9d7AO4s96IdpdfwJkQ.png)

Si se cierra sesión con un usuario que no es el principal, aparecerá la misma ventana, pero solo servirá para elegir a qué usuario se quiere cambiar.