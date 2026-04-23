# FAQ - TPV - ¿Cómo configurar las cuentas del TPV para cobros en caja y en efectos?

TABLA DE CONTENIDOS

  * Introducción
  * CASO 1 - Añadir un subcuenta al efecto tarjeta que no está en la domiciliación
  * CASO 2 - Añadir un subcuenta al efecto tarjeta y que sea creada en la domiciliación
  * CASO 3 - Añadir un subcuenta al efecto tarjeta y que al cobrar un efecto de cliente el apunte vaya a esta cuenta.
  * Anticipos
  * Efectos

###   

### Introducción

Para empezar a configurar las cuentas en AHORA TPV , si necesitas diferenciar por diferentes bancos tendrás que tener varias formas de pago con tipos de efectos diferentes, de forma que en el mantenimiento de caja se pueda asignar una subcuenta diferente a cada tipo de efecto.

  

Esta configuración, no obstante, sólo es aplicable a cualquier forma de pago que no sea contado. La subcuenta para los cobros al contado es la definida en la propia Caja.

  

Estas formas de pago se indican en el formulario que ves a continuación. Accede a el desde el objeto (pantalla) caja- Menú Mantenimiento - Formas de pago , y añade las subcuentas en la pestaña "Tipos de efecto".

  

![](../../docs_assets/images/S2-YP6jKCF89A6H-JDfJG3pumzszGVu8jw.png)

  

 * _NOTA:_ Para ampliar información acerca de la configuración del objeto caja consulta el artículo [TPV - Configurar una segunda caja sin asistente Tiendacore](../TPV%20-%20Configuración%20y%20parámetros/TPV%20-%20Configurar%20una%20segunda%20caja%20sin%20asistente%20Tiendacore.md) , en el mismo encontrarás un índice donde se explica cada una de las secciones del objeto.


### CASO 1 - Añadir un subcuenta al efecto tarjeta que no está en la domiciliación

  

Si quieres indicar una subcuenta que no está en la domiciliación que has indicado en la caja, esta subcuenta debe ser creada o dada de alta en el ejercicio para que aparezca en el desplegable.

  

Para crearla dirígete a Menú(1) -Mantenimientos\- Estudio Económico - Cuentas - Subcuentas. Se abrirá el formulario de Subcuentas y debes pulsar la opción Nuevo(2).

  

![](../../docs_assets/images/CbzjHHsh8q-TWiW3Km2zNN1fnSGVH1eeAw.png)

  


_NOTA:_ Si quieres ampliar información acerca de las cuentas y subcuentas, consulta el siguiente artículo [ERP - Cuentas y Subcuentas](FAQ - TPV - ¿Cómo configurar las cuentas del TPV para cobros en caja y en efectos-.md)


Esta cuenta se habrá creado en el ejercicio y ya podrás seleccionarla en el combo.

  

![](../../docs_assets/images/84EJ400Y9m2OV2k8cUhPE7qR1TUuXlwYzg.png)

  

Si quieres que contabilice en el cierre, debes marcar el check "Contabiliza" y en los apuntes del cierre de caja verás reflejado este cobro.

  

![](../../docs_assets/images/ItsJwd6tiasFHa80kf59UMhN0nrLkpeiWA.png)

  

### CASO 2 - Añadir un subcuenta al efecto tarjeta y que sea creada en la domiciliación

Para que una cuenta esté en la domiciliación o mejor dicho en todas las domiciliaciones, debe estar creada desde la pantalla de "Configuración de subcuentas".

Crear un tipo de cuenta (1) , después debemos asociarlo al objeto domiciliaciones (2) y por último indicar la cuenta(3) . para que quede asociada al objeto debes pulsar Cear Faltantes(4) .

  

![](../../docs_assets/images/kcEVEd_aEZr9tA0kgL_W3xUdUKAxkW_h1g.png)

  

 * IMPORTANTE: Dada la complejidad de esta pantalla y la repercusión que puede tener un cambio en los movimientos contables, debe ser utilizada únicamente por alguien con conocimientos de la misma. Consulta este artículo para aprender más acerca de esta pantalla[ERP - Tipos de Operaciones y Tipos de Cuentas](https://ayuda.ahora.es/erp/2026.03/ERP/Contabilidad/ERP%20-%20Tipos%20de%20Operaciones%20y%20Tipos%20de%20Cuentas/).


Después ya nos aparecerá incluida en todas las domiciliaciones de empresa.

  

![](../../docs_assets/images/b380wb7YHbmLlr7PtCPOnUPijgTshLByaA.png)  

  

CASO 3 - Añadir un subcuenta al efecto tarjeta y que al cobrar un efecto de cliente el apunte vaya a esta cuenta.

  

La gestión de efectos en AHORA TPV es sencilla, si necesitas cambiar constantemente la domiciliación, deberás utilizar la gestión de cobros en AHORA ERP que te permite elegir una domiciliación en cada cobro.

  

Para que los cobros de efectos de cliente que se realizan a través de tarjeta vayan a la cuenta de tarjeta es necesario que la cuenta sea de tipo 13 - Abonos y cargos de tesorería y este incluida dentro de una domiciliación.

  

Si cambiamos  esta cuenta en la domiciliación de la caja (1) , _todos los cobros de contado_ también irían a esta cuenta con lo cual, deberemos crear una domiciliación puente.

  

 * _NOTA:_ Si quieres aprender a crear una domiciliación consulta el siguiente artículo [ERP- Domiciliaciones Empresa](https://ayuda.ahora.es/erp/2026.03/ERP/Cartera%20de%20cobros%20y%20pagos/ERP-%20Domiciliaciones%20Empresa/).


En este ejemplo será la domiciliación CAJA EMPRESA que tendrá lasubcuenta 570000003(2) , cuenta por la que vamos a querer cobrar nuestros efectos en tarjeta.

  

![](../../docs_assets/images/MvzlZ9xTyhntVbwMQb8Pk3QL7J6-2rTDpA.png)

  

En el objeto caja tendremos nuestra domiciliación asociada(1) y a continuación con la domiciliación puente y la subcuentaya creada , podemos seleccionarla en el desplegable de subcuenta de la pestaña de tipos de efectos (2).

Si cobramos un efecto desde AHORATPV , el apunte ya se realizará sobre esta cuenta que hemos indicado en el mantenimiento para el efecto de tarjeta y si hacemos el cierre se realizará el apunte sobre la cuenta correspondiente a la domiciliación asociada a la caja (3).

  

![](../../docs_assets/images/H2D28mlFk_eXYlU_dWKANmcOn1U5hZg9qA.png)

  

### Anticipos

  

En las versiones 4.4.2400.128 y 5.0.0.39 se incluyó la funcionalidad de los apuntes contables a las subcuentas de las formas de pago. Hasta estas versiones, la generación de un anticipo con una forma de pago que no generaba efecto, se realizaba sobre la cuenta de la caja por interpretarlo como un movimiento de caja.

  

Al añadir esta funcionalidad también se incluyó una restricción: si la forma de pago tiene más de una línea (CONTADO + TARJETA) y los tipos de efectos de esas líneas tienen subcuentas diferentes, se mostrará un error impidiendo la generación del anticipo.

  

De esta forma se evita que, al generar los apuntes partidos del anticipo (50% contado y 50% tarjeta), ambos apuntes se hagan sobre la misma subcuenta cuando debería hacerse sobre subcuentas diferentes.

  

    

IMPORTANTE:
El campo de subcuenta a nulo se entiende como subcuenta de la caja. Por tanto, un nulo y una subcuenta diferente a la de la caja también son consideradas dos subcuentas diferentes y dará error.

  

### Efectos

  

En las versiones 5.0.0.82 se incluye la posibilidad, en el ERP, de generar efectos para las formas de pago de tipo contado. Esta modificación no es aplicable en la TPV para los siguientes casos:

  * Para la forma de pago cuyo tipo de efecto esté establecido como "Es contado": normalmente la forma de pago 0 (Contado). Los cobros de TPV realizados con esta forma de pago (tipo de efectos) irán a la subcuenta de caja siempre, independientemente de lo que se haya establecido en la configuración de la Forma de Pago del ERP.
  * Para las formas de pago cuyo tipo de efecto esté establecido como "Contabiliza": las formas de pago con un tipo de efecto "Contabiliza" no genera efectos en cartera aunque esté así establecido en la configuración del ERP.

Para aquellas formas de pago con tipos de efecto que no sean "Es Contado" ni "Contabiliza" sí se aplicarán las modificaciones incluidas en la versión 5.0.0.82. 

  

La novedad respecto a versiones anteriores es que los tipos de efectos que generan efectos en cartera se pueden marcar para que se den por cobrados de forma automática al actualizar la factura.  
  
![](../../docs_assets/images/HtH0mfaIr3LbUThT7_wt3WCJhjUckYNrmw.png)

  

Si se habilita este check, siempre que se cumplan los puntos mencionados anteriormente (no es contado ni contabiliza en TPV), el efecto generado en cartera se dará por cobrado directamente estableciendo como domiciliación del efecto la domiciliación asociada a la Caja de la TPV.