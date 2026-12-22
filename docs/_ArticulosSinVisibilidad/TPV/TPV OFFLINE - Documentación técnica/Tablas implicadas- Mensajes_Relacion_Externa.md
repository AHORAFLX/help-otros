# Tablas implicadas: Mensajes_Relacion_Externa

En los procesos de comunicación encontramos determinados casos o mensajes en los que se requiere que exista una relación directa entre los registros generados en ambas bases de datos. En esta tabla se encuentra la relación entre dichos objetos a nivel de clave primaria de ambas tablas.

  

Ejemplo:

El movimiento de caja de tienda generado con identificador 5, al llegar a Central genera un movimiento con identificador 11. La forma de relacionar ambos se lleva a cabo en esta tabla, de forma que, si necesitáramos reenviar un mensaje de Central a Tienda con el idMovimiento, en lugar de enviar el identificador local (valor 11) se cambiaría de forma automática por el remoto (valor 5) y la Tienda tendría la vinculación correcta con su propio dato.

  

![](../../../docs_assets/images/_v-Ivn3XOpGWPAv1IH8qt1AKNoBCE3mxIg.png)

![](../../../docs_assets/images/6t1XrfY8sy6cmpN95QYCy09k8PJj8L-vEA.png)

Los campos de la tabla son:

  * IdAplicacionOrigen : identificador de la aplicación de la que proviene el dato que ha ocasionado la creación de un valor local.
  * Tabla : tabla sobre la que se guarda la relación (Ej. Cajas_Movimientos).
  * Clave : clave sobre la que se guarda la relación (Ej. IdMovimiento).
  * Valor : valor local generado para la relación (Ej. 11).
  * ValorRemoto : valor generado en la aplicación origen (Ej. 5).
  * IdDocAgrupacion : campo interno utilizado para agrupar diferentes claves a la hora de gestionar la relación.