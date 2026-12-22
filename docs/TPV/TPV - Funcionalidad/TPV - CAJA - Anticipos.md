# TPV - CAJA - Anticipos

## Menú Anticipos

  

Al pulsar el menú 'Anticipos', se expande el submenú con las opciones disponibles que vemos a continuación.

  * Ver anticipos
  * Generar anticipo
  * Generar vale regalo
  * Devolver anticipo
  * Consultar histórico de anticipos _(disponible desde versión 4.4.2400)._

  

Descubre en este vídeo la gestión completa de los anticipos en AHORA TPV. Aprende a generar anticipos y vales regalo, asócialos en la venta, consulta el histórico de anticipos y devuelve el anticipo o elimínalo.

<div class="video-wrapper"><iframe src="https://www.youtube.com/embed/0JTZDkwStr8?&amp;wmode=opaque" title="YouTube video player" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>

  

En las siguientes secciones dentro de esta página se explica cada una de las opciones del menú anticipos.

  

![](../../docs_assets/images/d78s6kEg_OFyj-cI9Pa7W9zG-9uJZO40gw.png)

  

  

### Ver anticipos

  

Los anticipos se consultan por el cliente, por lo que para que este botón "Ver anticipos" se habilite, será necesario tener un ticket abierto con el cliente cuyos anticipos se van a consultar, podemos ver el cliente seleccionado en la cabecera del ticket o cambiar el cliente mediante la acción del ticket "Cambiar de cliente".

  

Una vez seleccionado el cliente según se indica en el párrafo anterior, pulsaremos el botón "Ver anticipos" y se abrirá la pantalla para ver el listado de los anticipos que el cliente tiene asociados.

En esta pantalla, se podrá filtrar por cada una de las columnas que se muestran, tal y como se explica en el artículo [TPV - BUSCADORES - Búsqueda por columnas](../TPV%20-%20Entorno/TPV%20-%20BUSCADORES%20-%20Búsqueda%20por%20columnas.md)

  

![](../../docs_assets/images/oMezAkCTREZ8_EA6Yvxac940jGmQFIXVhg.png)

  

  

  

### Generar Anticipo

  

La opción 'Generar anticipo' despliega un formulario donde cumplimentar los datos para generar un nuevo anticipo. En esta pantalla se encuentran los campos:

  

![](../../docs_assets/images/eN97Ak0xARuJXEzL2N0mr1ebgk-wZbtalg.png)

  

  

  * Descripción: descripción del anticipo. Esta descripción aparecerá en el buscador de anticipos.
  * Fecha: fecha del anticipo, no podrá ser anterior a la de apertura de la caja.
  * Cliente: cliente al que asociar el anticipo.
  * Contacto: contacto del cliente que entrega el anticipo.
  * Forma de pago: forma de pago del anticipo. No tiene porqué que coincidir con la forma del pago del cliente, pues éste puede, por ejemplo, tener una forma de pago a crédito y querer abonar el anticipo en contado.
  * Importe: importe del anticipo.
  * Generar Factura: Al marcarlo aparecerá un desplegable para seleccionar el IVA. En los anticipos no se asignará a la factura si este tiene un IVA diferente al ticket.

  

Una vez generado, el sistema nos informa mediante una notificación y nos pregunta si deseamos imprimir el anticipo.

  

![](../../docs_assets/images/c-H-cMBgsInnU3sJUtIwWgDxskstZK86eA.png)  

  

  

El anticipo está diseñado en formato de listado HTML y se puede configurar según las necesidades del cliente desde el [configurador de documentos](../TPV%20-%20Impresión%20y%20Reporting/TPV%20-%20Configurar%20Documentos.md).

  

Generar vale regalo

  

Este proceso genera un vale regalo. El vale regalo se considera un anticipo, por lo que en el momento de consultar los anticipos del cliente, si éste ha comprado algún vale regalo, también aparecerá en el listado.

Se puede consultar la información detallada en el siguiente artículo: [TPV - CAJA - Anticipos - Generar vale regalo.](TPV%20%20-%20CAJA%20-%20Anticipos%20-%20Generar%20vale%20regalo.md)

  

  

### Devolver Anticipo

  

La opción 'Devolver anticipo' despliega la pantalla de búsqueda de anticipos. En primer lugar seleccionaremos el anticipo a devolver.

  

![](../../docs_assets/images/bjlpT7DvtNNa2xFp7XD-DHBaDVx0Gw5i3Q.png)

  

A continuación, seleccionamos la forma de pago utilizada para realizar la devolución.

  

![](../../docs_assets/images/kNzz542wGRrAmdDkZhQKJImVan8Gbtritw.png)  

  

  

Una notificación informa de que el anticipo ha sido devuelto correctamente.

  

![](../../docs_assets/images/_bvQ-hQA9df2E2So5V1oP4p6gnkK6bVkVQ.png)  

Consultar histórico de anticipos

  

Desde la versión 4.4.2400 en el menú CAJA -> Anticipos se encuentra un nuevo submenú -> "Histórico de anticipos" que ejecuta el proceso de búsqueda del histórico de anticipos. 

  

![](../../docs_assets/images/X5Ct6AOvXk8rHfUu6J-Nv614QoB52MUmmg.png)  

Esta búsqueda no condiciona tener un cliente seleccionado y muestra un histórico de todos los anticipos de cliente y sus estados, los resultados de búsqueda se presentan de la siguiente manera.

  

![](../../docs_assets/images/WlDI7XwfmgKIPst8Y6HXHORwBMTdKFeF1A.png)

  

En los resultados de la búsqueda se puede exportar a Excel o pdf, a través del menú contextual, se puede imprimir el anticipo o abrir el mismo para consultar el detalle de sus datos en una nueva ventana. 

  

![](../../docs_assets/images/Or1OU41_wj_KMZEePk3L7mSZu7vuKqo0vg.png)

  

Al pulsar la opción Ver anticipo, el modelo o ventana de anticipo presenta el siguiente aspecto.

  

![](../../docs_assets/images/6pyloYI25l5uGaibYV1Dp2kffSInwwOeNw.png)

 * Nota:_La opción de Imprimir del histórico solo podrá utilizarse cuando el estado sea GENERADO (0), ya que no tiene sentido reimprimir un anticipo ya consumido._

 *