# TPV - VENTAS - Inserción rápida

La inserción rápida permite añadir directamente artículos al ticket sin tener que pasar por la ventana de gestión de líneas.

### Activar la inserción rápida

  

Para poder hacer uso de la inserción rápida, el primer paso es activarla desde la TPV, accedemos a la configuración de entorno , disponible en el apartado configuración.

![](../../docs_assets/images/0GEiMiz6dk-62VhTQT72qXcuGuhiUTGHoQ.png)  

Una vez accedido al configurador, activamos la inserción rápida.

![](../../docs_assets/images/4h7YavmeHZuD38-q5FQ3GOE9xvRzTEArWw.png)  

Una vez guardado , la inserción rápida está activada, aunque la configuración no tendrá efecto hasta reiniciar la aplicación.

  

### Casos de uso

  

La inserción rápida añadirá automáticamente los artículos al ticket sin tener que pasar por la ventana de gestión de líneas, mientras el artículo no se encuentre en una de las siguientes situaciones:

  * El precio del artículo es 0: Si el precio del artículo es 0, por defecto se mostrará la ventana de gestión de líneas aunque la inserción rápida esté activada. Si se quiere evitar que la ventana de gestión de líneas se muestre en este caso, será necesario activar el parámetro TPV_INSERCION_DIRECTA_CON_PRECIO_CERO.
  * El artículo tiene propiedades o números de serie : Si el artículo tiene propiedades o número de serie, mientras no se inserte por código de barras, será necesario especificar las propiedades/número de serie en la ventana de gestión de líneas.
  * Es un artículo con lotes: Los artículos con lotes muestran siempre la ventana de gestión de líneas.

  

### Bloquear inserción de artículos de precio 0

  

Desde la versión 4.4.2400.76 se incluye la opción de bloquear la inserción de artículos cuando el precio del artículo sea 0.

  

Para habilitar esta opción hay que activar el parámetro TPV_RESTRINGIR_LINEAS_CON_PRECIO_CERO , y una vez activo, al intentar insertar un artículo con precio 0, este no se insertará, y se notificará lo ocurrido a través de un aviso:

  

![](../../docs_assets/images/Fp-YvFXMoQudHuCvVWxuRjvGaA_JytZTHQ.png) ![](../../docs_assets/images/koUiqI2tb77wTcRmxRXzPMajsmVC0npoKw.png)

Los artículos con promociones o los conjuntos no se ven afectados por esta limitación, y se les permite insertar artículos con precio 0, si forman parte del conjunto/promoción.