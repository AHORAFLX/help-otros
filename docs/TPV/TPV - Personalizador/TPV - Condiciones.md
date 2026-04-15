# TPV - Condiciones

Una de las funcionalidades específicas de la personalización de AHORA TPV es la posibilidad de asignar condiciones a determinados elementos de la personalización, concretamente a menús, procesos y subprocesos.

  

![](../../docs_assets/images/net8TEQzasedBRISSliFkaOCw8TrkVjQ3Q.png)

  

![](../../docs_assets/images/-iaKK2EuuwWK15RfUjZyU6KIzmM_RZEciw.png)

  

![](../../docs_assets/images/rNm7QPSfydnmfQNAZxE_gchGMzJc6_TVuw.png)

  

Desde el correspondiente botón Condiciones , se puede acceder a una nueva ventana desde donde se establecerán las condiciones específicas de ejecución o visualización del menú, proceso o subproceso.

  

La idea principal de esta funcionalidad es poder ocultar o sombrear botones de la TPV, así como evitar la ejecución de determinados procesos o subprocesos, dependiendo de una serie de condiciones aplicables a la ejecución de cada uno de los elementos sobre los que se definen.

  

![](../../docs_assets/images/qUtc6BYrfQbbwFcHsCGgDjVXEmrekdmW0A.png)

  

En esta ventana se encuentran las opciones para añadir una nueva fila o eliminar la selección de una o varias filas (1).

Debajo de los botones de opciones (2) , se visualiza una tabla donde se encuentran las condiciones ya establecidas, si las hay, y donde se van a insertar las condiciones nuevas. Las columnas que presenta la tabla de condiciones son:

  * Variable: el campo con el prefijo de la tabla al que se le va a establecer la condición.
  * Función: Nombre de la función.
  * Operador: El operador lógico que evalúa el valor. Puede ser igual a (==) o diferente de (!=).![](../../docs_assets/images/zQ6VwiE7XleDEZjSjnyq7kImT6wU-V6YMQ.png)
  * Valor: El valor que debe tener la variable para que se cumpla la condición, éste puede ser alfanumérico. Para el ejemplo se van a establecer las condiciones siguientes:
    * Que el IdCierre sea igual a 0
    * Que la IdApertura sea igual a 0

  

  

Si se va a indicar una función, la forma de indicarla es como se ve en la imagen de ejemplo a continuación.

  

![](../../docs_assets/images/Umkfc8r9E2TAJyPYi1zWaCuq4RvhHrEo5Q.png)

  

Al cerrar las condiciones con el aspa, se guardarán automáticamente los cambios.
_NOTA:_

_La función debe hacerse de una forma determinada, es obligatorio que sea una función de tabla y debe de devolver siempre un valor booleano. Puedes consultar el siguiente artículo_[ _TPV - Ejemplo de función para establecer condiciones_](TPV%20-%20Ejemplo%20de%20función%20para%20establecer%20condiciones.md) _para ver un ejemplo._

  

La validación de las condiciones es en el orden establecido en las misma, de forma que si al revisarlas hay una que no se cumple se procederá a la cancelación de la ejecución del proceso, a la ocultación del botón del menú o menú sobre el que se haya aplicado. Des esta forma, por ejemplo, podemos crear procesos (botones) que sólo se muestren cuando la caja esté abierta, cuando exista un ticket cargado en un determinado estado, cuando estemos en un entorno Offline, etc.