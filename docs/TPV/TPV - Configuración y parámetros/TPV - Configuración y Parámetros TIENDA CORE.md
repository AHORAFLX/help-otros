# TPV - Configuración y Parámetros TIENDA CORE

### Asistente de configuración

  

[](http://documentacion.ahora.es/display/AI/AHORA+Install)

Tras utilizar el producto [AHORA Install](http://documentacion.ahora.es/display/AI/AHORA+Install) en el despliegue de productos AHORA, es necesario acceder aAHORA ERP y utilizar la funcionalidad Tiendacore del Asistente de configuración de empresa.

  

### Pero, ¿qué es Tiendacore?

  

Tiendacore es un asistente que se encuentra dentro del Asistente de configuración de empresa de AHORA EXPRESS.

  
A continuación puedes ver el vídeo de utilización del asistente de configuración y Tiendacore.

  

<div class="video-wrapper"><iframe src="https://www.youtube.com/embed/Qrl0Jzq7uic?&amp;wmode=opaque" title="YouTube video player" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>

Al seleccionar la opción ' Instalar Base de Datos' en el proceso de instalación de AHORA Install, la base de datos será nueva y estará vacía. Por lo tanto, la primera vez que se acceda al ERP, el asistente se activará de forma automática y será necesario aplicar la configuración de AHORA Express. 

  

~~S~~ i ya disponemos de una base de datos, conectaremos AHORA API a nuestra base de datos ya instalada y con su configuración previa, accederemos al asistente a través del menú de la aplicación. 

  

En caso de haber seleccionado el Check de Datos Demo , la base de datos que hayamos configurado, se poblará de datos de demo, entre los que ya se encuentra configurada la aplicación AHORA TPV. Únicamente será necesario dirigirse a AHORA ERP, crear la conexión y establecer el CIF de la empresa desde la opción AHORA Express del Asistente de configuración. Que al igual que en la opción anterior "Instalar Base de datos", se activará de forma automática en nuestro primer acceso.

  

    
    
    NOTA :
    Si necesita ampliar información sobre la utilización del asistente para esta configuración, consulte el manual disponible "Asistente de configuración"

  

### ¿Qué configura el asistente Tiendacore?

  

En la siguiente sección se explican en detalle los parámetros a activar. Este asistente activa el objeto caja ejecutando, de forma interna, un proceso en Base de Datos y configura:

  * La primera caja, que será la "CAJA 0".
  * La cuenta contable de caja y cuentas de descuadre, ingresos y gastos.
  * Creación del cliente con forma de pago contado o cliente genérico asociado a la caja. -> Si ya existen clientes creados esta opción no se deberá seleccionar.
  * En este sentido, se evita que el usuario tenga que aplicar la configuración adicional. La "CAJA 0" quedará configurada para empezar a trabajar con el TPV. Únicamente habrá que tener en cuenta la asociación y/o creación de las formas de pago con las que trabajar después. Por defecto viene asociada la forma de pago contado, y se tendrá que asociar el empleado a la caja desde el formulario de la caja. 

Después de realizar la configuración de AHORA Express, a través del Asistente de configuración, configuraremos Tiendacore siguiendo los pasos que se muestran a continuación.

  

  

PASO 1

  

En el primer paso de este ejemplo, iniciamos el asistente de configuración seleccionando la opción de la sección Tiendacore.

![](../../docs_assets/images/idh-vMVFvxEzmL6yG8n-kn9-gz0IGJC7-g.png)

  

  

PASO 2

  

A continuación, en la pantalla de 'Bienvenida', seleccionamos el menú TPV en el lateral izquierdo de la pantalla según se muestra en la imagen a continuación. 

![](../../docs_assets/images/Rku60TFVQJRNb6EhcMNhSMevBtM4rGA4qw.png)

  

PASO 3

  

En este paso se debe seleccionar 'TPV' en el menú lateral. Esta es la última opción del configurador antes de continuar con la activación de parámetros 

![](../../docs_assets/images/p5Mc8e8L9x7xs77wnktsBlbhfAXZMIBCCQ.png)

  

PASO 4

  

Después, se abre un nuevo asistente de pantalla donde se puede seleccionar y activar una serie de parámetros que se explicarán más adelante. A modo de ejemplo, se visualizarán las imágenes que mostramos a continuación. 

Utilizando la barra de desplazamiento se puede bajar hasta el final de la pantalla y terminar la configuración. 

Las dos capturas siguientes muestran los parámetros que se pueden activar.

  

    
    
    IMPORTANTE : Se ha mantenido al máximo la compatibilidad con sus predecesores. No obstante, se debe tener en cuenta que existen parámetros obsoletos para AHORA TPV.

  

![](../../docs_assets/images/m8Wjov8sYcCPfiHyFQ22QAvlog2fdvqbUQ.png)![](../../docs_assets/images/uDpRT_8AWfaGKEkhmr7RAe8fXOwviHamTw.png)  

  

  

### Parámetros

  

A continuación, se explica cada uno de los parámetros que hemos visto activados en la captura anterior. Este artículo corresponde a la parte funcional, no obstante se van a incluir los nombres de los parámetros por si se quieren activar/desactivar de forma manual sin el asistente.

  

<table class="fr-no-borders fr-alternate-rows" style="width: 100%; margin-left: calc(0%);"><tbody><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(41, 105, 176);">Texto</span></strong></td><td style="width: 39.97%;"><strong><span style="color: rgb(41, 105, 176);">Descripción</span></strong></td><td style="width: 30.0857%;"><strong><span style="color: rgb(41, 105, 176);">Parámetro/Proceso</span></strong></td></tr><tr><td style="width: 29.9443%;"><font><span style="color: rgb(40, 50, 78);"><strong>Configurar TPV</strong></span></font></td><td style="width: 39.97%;"><font>Se activa de forma automática, sin este campo de tipo check marcado no se ejecuta el proceso necesario en BBDD.</font></td><td style="width: 30.0857%;"><span style="color: rgb(0, 0, 0);">pConfigurar_TPV</span></td></tr><tr><td style="width: 29.9443%;"><font><strong><span style="color: rgb(40, 50, 78);">¿Va a trabajar con Plantas en la TPV?</span></strong></font></td><td style="width: 39.97%;"><font>Indica si se ha de permitir la selección de plantas en la TPV</font></td><td style="width: 30.0857%;"><font><span style="color: rgb(0, 0, 0);">TPV_USAR_PLANTAS</span></font></td></tr><tr><td style="width: 29.9443%;"><strong style="box-sizing: border-box; font-weight: 700; color: rgb(0, 0, 0); font-family: Tahoma, Geneva, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-style: initial; text-decoration-color: initial;"><span style="box-sizing: border-box; color: rgb(40, 50, 78);">Modificar precio/descuento</span></strong></td><td style="width: 39.97%;">P<span style="font-family: Tahoma,Geneva,sans-serif;">ermite modificar el precio y el descuento en la edición de línea de ticket</span></td><td style="width: 30.0857%;"><span style="font-family: Tahoma,Geneva,sans-serif;"><span style="color: rgb(0, 0, 0);">TPV_MODIF_PRECIODTO</span></span></td></tr><tr><td style="width: 29.9443%;"><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(40, 50, 78);">Cuenta de Caja</span></strong></span></td><td style="width: 39.97%;"><span style="color: rgb(0, 0, 0); font-family: Tahoma, Geneva, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;">La cuenta de caja, por defecto, es la 570000000 (según a los dígitos que estén configuradas las subcuentas en la contabilidad). Es posible indicar otra seleccionando en el campo desplegable.</span></td><td style="width: 30.0857%;">TPV_CUENTA_CAJA</td></tr><tr><td style="width: 29.9443%;"><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(40, 50, 78);">Crear cliente de caja</span></strong></span></td><td style="width: 39.97%;"><span style="font-family: Tahoma,Geneva,sans-serif;">Crea un cliente genérico para la caja, es requerido para poder asociarlo en la ficha de la caja y realizar ventas.</span></td><td style="width: 30.0857%;">TPV_CREAR_CLIENTE</td></tr><tr><td style="width: 29.9443%;"><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(40, 50, 78);">Generar movimientos de caja</span></strong></span></td><td style="width: 39.97%;">Permite realizar movimientos de caja de entrada y salida</td><td style="width: 30.0857%;">TPV_MVTOSCAJA</td></tr><tr><td style="width: 29.9443%;"><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span dir="ltr" style="color: rgb(40, 50, 78);">¿Se permiten modificar los movimientos de entrada y salida de caja?</span></strong></span></td><td style="width: 39.97%;"><span dir="ltr" style="font-family: Tahoma,Geneva,sans-serif;">Sí, en caso de que el check esté activado. Necesario para permitir el borrado de los movimientos de caja en acciones como el cambio de forma de pago.</span></td><td style="width: 30.0857%;"><br/>TPV_PERMITIR_MODIF_MVTOS_E_S</td></tr><tr><td style="width: 29.9443%;"><br/><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(40, 50, 78);">Cuenta Descuadre</span></strong></span></td><td style="width: 39.97%;"><span style="font-family: Tahoma,Geneva,sans-serif;">Subcuenta contable para los descuadres<span style="font-family: Tahoma,Geneva,sans-serif;">  </span></span></td><td style="width: 30.0857%;">SUBCUENTADESCUADRE</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">¿Quiere utilizar las listas de precios de cliente además de las asociadas a la caja?</span></strong></td><td style="width: 39.97%;">Permite utilizar la lista de precios del cliente sin necesidad de añadirlas a la caja </td><td style="width: 30.0857%;">LISTAPRECIOS_CLIENTE</td></tr><tr><td style="width: 29.9443%;"><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(40, 50, 78);">¿Quiere que en el cierre de la caja se contabilice el descuadre?</span></strong></span></td><td style="width: 39.97%;"><span style="font-family: Tahoma,Geneva,sans-serif;">Activado el check, se aceptará la opción. Desactivado no lo hará.</span></td><td style="width: 30.0857%;">TPV_CIERRE_CONTABILIZAR_DESCUADRE</td></tr><tr><td style="width: 29.9443%;"><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(40, 50, 78);">¿Trabaja con Anticipos en la TPV?</span></strong></span></td><td style="width: 39.97%;"><span style="font-family: Tahoma,Geneva,sans-serif;">Activado el check se aceptará la opción. Desactivado no</span></td><td style="width: 30.0857%;">TPV_ANTICIPOS</td></tr><tr><td style="width: 29.9443%;"><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(40, 50, 78);">¿Va a querer emitir vales descuento y vales regalo desde la TPV?</span></strong></span></td><td style="width: 39.97%;"><span style="font-family: Tahoma,Geneva,sans-serif;">Activado el check se aceptará la opción. Desactivado no</span></td><td style="width: 30.0857%;">TPV_DEVOL_REGALO</td></tr><tr><td style="width: 29.9443%;"><span style="color: rgb(40, 50, 78);"><strong>¿Quieres poder llevar una gestión de cobros sencilla de clientes de crédito desde la TPV?</strong></span></td><td style="width: 39.97%;">Permite realizar una sencilla gestión de cobros, total o parcial</td><td style="width: 30.0857%;">TPV_GESTIONCOBROS</td></tr><tr><td style="width: 29.9443%;"><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(40, 50, 78);">¿Quiere poder realizar pedidos y dejarlos pendientes desde la TPV?</span></strong></span></td><td style="width: 39.97%;"><span style="font-family: Tahoma,Geneva,sans-serif;">Activado el check se aceptará la opción. Desactivado no</span></td><td style="width: 30.0857%;">TPV_PEDIDOS_PDTES</td></tr><tr><td style="width: 29.9443%;"><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(40, 50, 78);">¿Quiere que desde la TPV se puedan crear y/o modificar clientes de crédito</span></strong><span style="color: rgb(40, 50, 78);"><strong>/DtoPP)?</strong></span></span></td><td style="width: 39.97%;"><span style="font-family: Tahoma,Geneva,sans-serif;">Activado el check se aceptará la opción. Desactivado no</span></td><td style="width: 30.0857%;">TPV_ALTAMODIFCLIENTESCRED</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">¿Quiere usar en la TPV los datos económicos de los clientes de crédito(dto/DtoPP)?</span></strong></td><td style="width: 39.97%;">Indica si se han de utilizar los datos económicos (Descuento y DescuentoPP) de la ficha del cliente en la TPV</td><td style="width: 30.0857%;">TPV_USAR_DATOS_ECONOMICOS</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">¿Quieres permitir realizar tickets con importe a cero?</span></strong></td><td style="width: 39.97%;">Indica si se permiten tickets de importe 0</td><td style="width: 30.0857%;">TPV_PERMITIR_TICKETS_0</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">¿Quiere que en el cierre se realice una factura por cada ticket de cliente contado?</span></strong></td><td style="width: 39.97%;">Indica si en el proceso de cierre de Caja se realiza un apunte por cada Ticket de venta del Cliente Contado, en vez de un único apunte que agrupe todas las ventas.</td><td style="width: 30.0857%;">TPV_FACTURAR_POR_TICKET</td></tr><tr><td style="width: 29.9443%;"><span style="font-family: Tahoma,Geneva,sans-serif;"><strong><span style="color: rgb(40, 50, 78);">¿Quiere poder generar albaranes a clientes de crédito?</span></strong></span></td><td style="width: 39.97%;"><span style="font-family: Tahoma,Geneva,sans-serif;">Activado el check se aceptará la opción. Desactivado no</span></td><td style="width: 30.0857%;">TPV_ALBARANCREDITO</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">Decimales que desea utilizar para las cantidades</span></strong></td><td style="width: 39.97%;">Indica los decimales que quieres utilizar en la cantidad</td><td style="width: 30.0857%;">TPV_DECIMALES_CANTIDAD</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">Decimales que desea utilizar para los descuentos</span></strong></td><td style="width: 39.97%;">Indica los decimales que quieres utilizar en la cantidad</td><td style="width: 30.0857%;"><br/>TPV_DECIMALES_DESCUENTO</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">Decimales que desea utilizar para los precios</span></strong></td><td style="width: 39.97%;">Indica los decimales que quieres utilizar en el precio unitario del artículo</td><td style="width: 30.0857%;">TPV_DECIMALES_PRECIO</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">¿Solo puede vender tickets a clientes de la delegación?</span></strong></td><td style="width: 39.97%;">Indica si se restringe las vistas de tickets, facturas y cobros por delegación.</td><td style="width: 30.0857%;">TPV_RESTRINGIR_CLIENTES_DELEGACION</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">¿Quiere poder modificar la forma de pago en la cabecera de los tickets?</span></strong></td><td style="width: 39.97%;">Indica si se puede cambiar la forma de pago en los tickets a clientes de crédito</td><td style="width: 30.0857%;">TPV_MODIFICAR_FORMA_PAGO</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">¿Quiere que se abra el cajón al abrir la ventana de cobro?</span></strong></td><td style="width: 39.97%;">Indica si se lanza el proceso de abrir cajón cuando se abre el formulario de condiciones de venta</td><td style="width: 30.0857%;">TPV_ABRIRCAJON</td></tr><tr><td style="width: 29.9443%;"><span style="color: rgb(40, 50, 78);"><strong>¿Quieres utilizar la tableta de firmas?</strong></span></td><td style="width: 39.97%;">Se activará la captura de firmas de la TPV para los objetos marcados en la caja.</td><td style="width: 30.0857%;">TPV_PEDIRFIRMA</td></tr><tr><td style="width: 29.9443%;"><span style="color: rgb(40, 50, 78);"><strong>¿Quieres trabajar con los precios a PVP? Recuerda que es necesario realizar una configuración adicional.</strong></span></td><td dir="ltr" style="width: 39.97%;">Indica si la TPV mostrará los precios con el impuesto incluido.<br/></td><td style="width: 30.0857%;">TPV_PRECIOS_CON_IVA</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">¿Quieres activar la gestión de logística?</span></strong></td><td style="width: 39.97%;">Habilitar traspasos entre tiendas desde TPV</td><td style="width: 30.0857%;">TPV_ACTIVAR_TRASPASOS</td></tr><tr><td style="width: 29.9443%;"><br/><strong><span style="color: rgb(40, 50, 78);">¿Quieres activar la gestión sencilla de compras?</span></strong></td><td style="width: 39.97%;"><br/>Mostrar compras en TPV</td><td style="width: 30.0857%;">TPV_ACTIVAR_COMPRAS</td></tr><tr><td style="width: 29.9443%;"><br/></td><td style="width: 39.97%;"><br/></td><td style="width: 30.0857%;"><br/></td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">Indica el importe máximo para cobrar con la forma de pago contado</span></strong></td><td style="width: 39.97%;">Importe máximo de cobro mediante contado</td><td style="width: 30.0857%;">TPV_LIMITE_VENTAS_CONTADO</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">¿Quiere indicar qué artículos se visualizarán en cada caja?</span></strong></td><td style="width: 39.97%; vertical-align: top;">Indica si vamos a asociar artículos a las distintas cajas.</td><td style="width: 30.0857%;">TPV_ASOCIAR_ARTICULOS</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">Indica el importe máximo permitido para emitir una factura simplificada, en la moneda de la empresa.</span></strong></td><td style="width: 39.97%; vertical-align: top;">Importe máximo permitido para emitir una factura simplificada, en la moneda de la empresa</td><td style="width: 30.0857%;">TPV_IMPORTE_MAX_FACSIMPLIFICADA</td></tr><tr><td style="width: 29.9443%;"><br/><strong><span style="color: rgb(40, 50, 78);">¿Quieres activar la funcionalidad de fidelización de clientes?</span></strong></td><td style="width: 39.97%; vertical-align: top;"><br/>Indica si se trabaja con fidelización en la TPV.</td><td style="width: 30.0857%;">TPV_USAR_FIDELIZACION</td></tr><tr><td style="width: 29.9443%;"><strong><span style="color: rgb(40, 50, 78);">¿Quieres trabajar con balanzas?</span></strong></td><td style="width: 39.97%; vertical-align: top;">Indica si se trabajara con balanzas en la TPV.</td><td style="width: 30.0857%; vertical-align: top;">TPV_USAR_BALANZA</td></tr><tr><td style="width: 29.9443%;"><strong>¿Quieres trabajar con los pedidos creados desde el ERP y desde la TPV en ambas aplicaciones sin restricciones?</strong></td><td dir="ltr" style="width: 39.97%;">Indica si se permite trabajar con los pedidos creados desde el ERP y desde la TPV en ambas aplicaciones.</td><td style="width: 30.0857%;">TPV_PERMITIR_PEDIDOS_ERP</td></tr><tr><td dir="ltr" style="width: 29.9443%;"><strong>¿Quiere que las facturas se actualicen de forma automática tras su creación?</strong></td><td dir="ltr" style="width: 39.97%;">Se procederá a la actualización de las facturas en el cobro o en el cierre de caja.</td><td style="width: 30.0857%;">TPV_ACTUALIZAR_FACTURAS</td></tr><tr><td dir="ltr" style="width: 29.9443%;"><strong>¿Quiere utilizar la anulación de líneas en los tickets de venta?</strong></td><td dir="ltr" style="width: 39.97%;">Activa la anulación de líneas de ticket de ventas</td><td dir="ltr" style="width: 30.0857%;">TPV_ANULAR_LINEA_VENTA</td></tr><tr><td dir="ltr" style="width: 29.9443%;"><strong>¿Quiere trabajar con imacash?<br/></strong></td><td dir="ltr" style="width: 39.97%;">Indica si se trabajará con imacash en la tpv</td><td dir="ltr" style="width: 30.0857%;">TPV_USAR_IMACASH</td></tr><tr><td dir="ltr" style="width: 29.9443%;"><strong>¿Quiere habilitar la inserción directa para los artículos de precio cero?<br/></strong></td><td dir="ltr" style="width: 39.97%;">Indica si se insertarán directamente los artículos con precio cero</td><td dir="ltr" style="width: 30.0857%;">TPV_INSERCION_DIRECTA_CON_PRECIO_CERO</td></tr><tr><td dir="ltr" style="width: 29.9443%;"><strong>¿Quiere restringir la inserción de líneas en el ticket cuando el precio del artículo es cero?<br/></strong></td><td dir="ltr" style="width: 39.97%;">Indica si se restringe la inserción de líneas con precio a cero</td><td dir="ltr" style="width: 30.0857%;">TPV_RESTRINGIR_LINEAS_CON_PRECIO_CERO</td></tr><tr><td style="width: 29.9443%;"><br/></td><td style="width: 39.97%;"><br/></td><td style="width: 30.0857%;"><br/></td></tr><tr><td class="fr-highlighted" colspan="3" dir="ltr" style="width: 99.8607%; text-align: center;"><strong><span style="color: rgb(41, 105, 176);">OTROS PARÁMETROS</span></strong></td></tr><tr><td dir="ltr" style="width: 29.9443%; text-align: left;"><strong>Desde versión 5.0.0.32</strong></td><td dir="ltr" style="width: 39.97%; text-align: left;">Indica si se han de mostrar las notas de un cliente al seleccionarlo<br/></td><td dir="ltr" style="width: 30.0857%; text-align: left; vertical-align: middle;">TPV_MOSTRAR_NOTAS_CLIENTE</td></tr><tr><td style="width: 29.9443%; text-align: left;"><br/></td><td style="width: 39.97%; text-align: left;"><br/></td><td style="width: 30.0857%; text-align: left; vertical-align: middle;"><br/></td></tr></tbody></table>

 

    
    
    NOTA : Desde Fábrica, se recomienda utilizar el asistente de configuración del ERP para aplicar la configuración de AHORA TPV. No obstante, se podrán configurar el objeto caja y activar los parámetros necesarios de forma manual a través de la base de datos (ejecutando los procesos y modificando los valores de los parámetros necesarios) o desde AHORA ERP -> Sección Administración -> Parámetros de la aplicación.

  

### Acceso al Asistente de Configuración de AHORA ERP

  

Si ya disponemos de una base de datos en producción y queremos activar Tiendacore, podemos acceder al Asistente a través del programa AHORA ERP. 

  

Una vez en el ERP, desde elMenú de la aplicación→ Administración → Configuración → Asistente de configuración, se accede al asistente.

  

![](../../docs_assets/images/rGNiirzrhsTRbNNjSfDz3lZKjqIFxvPDMQ.png)

###   

### Compatibilidad

###   

En el TPV las ventas se realizan acorde a la normativa vigente, convirtiendo cada ticket al cobrarlo en una factura simplificada o factura completa si se trata de un cliente de crédito. 

  

En los TPV antiguos, se trabajaba dejando cada ticket en estado albarán, y una vez realizado el cierre, se procedía a realizar la/las facturas según el estado del parámetro ¿Quiere que en el cierre se realice una factura por cada ticket de cliente contado?IMPORTANTE :
    Si hemos cambiado a nuestros clientes de la aplicación TPV o TPV táctil antiguas a AHORA TPV, de forma automática, pasarán a trabajar como tuvieran configurado en las antiguas, siendo posible mantener la cambiar al nuevo sistema de trabajo, procediendo a la desactivación del parámetro:  TPV_GENERARALBARANAUTO*- > OFF. Este parámetro indica si se ha de generar un albarán actualizado cada vez que se genere un ticket. Prevalece sobre la opción de generar factura simplificada.
    
    _* Es responsabilidad del cliente emitir factura de todas sus ventas dentro de plazo y con los requisitos formales indicados por la Agencia Tributaria y el Reglamento de facturación, así como declarar el IVA en tiempo y forma, y con nuestra herramienta tiene los medios para hacerlo correctamente._ 
    

  

  

    
    
    NOTA :
    
    No es viable trabajar con el parámetro TPV_GENERARALBARANAUTO  activo y poder cambiar la forma de pago, debido a que se  tiene una agrupación de pedidos y albaranes en una sola factura. La forma de proceder realizando un abono.
    
    Este parámetro se habilitó para maximizar la compatibilidad con las TPV viejas, si se trabaja con factura simplificada no hay problema en cambiar forma de pago después del cierre
    
    Si el parámetro TPV_FACTURAR_POR_TICKET está a ON, al generarse una única factura por ticket no hay ningún problema en cambiar la forma de pago

  

 _  
_