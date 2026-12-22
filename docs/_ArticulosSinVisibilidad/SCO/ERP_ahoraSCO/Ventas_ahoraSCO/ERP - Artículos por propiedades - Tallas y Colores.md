# ERP - Artículos por propiedades - Tallas y Colores

Ahora ERP Express, nos permite crear artículos con propiedades asociadas. Estas propiedades definen alguna cualidad del artículo , al mismo tiempo, nos van a permitir dar de alta artículos que tengan más de una propiedad como el color y la talla.

El objetivo de este documento es explicar mediante un paso a paso, cómo utilizar esta nueva funcionalidad, poder pivotar según la propiedad escogida.  

De paso repasaremos cómo activar los parámetros necesarios y en que orden deben ser activados.

  

Parámetros

La activación de los parámetros, debemos realizarla en un orden determinado:

1 DEFINICIONPROD

2 STOCKPORPROPIEDADES

3 USAR_COLORES

4 USAR_TALLAS

5 USAR_TALLASYCOLORES

A continuación, se mostrarán una serie de pantallas donde se explica gráficamente el proceso de activación manual de los parámetros.

En el menú de inicio del ERP, entraremos en Administración -> Configuración -> Parámetros de la aplicación.

![Configuración del sistema](../../../../docs_assets/images/CroxwDcTYoWGsmTAf5h0jYuNbn2aosRPYA.png)

```vb
_Fig. 1 Configuración del sistema_
```
Desplegar PRODUCTO -> ARTÍCULOS -> DEFINICIÓN DE PRODUCTO y accedemos al primer parámetro.

![Configuración del sistema](../../../../docs_assets/images/ZQTX8s8p6LY0i2B-GZOfBfCgH-FpmDQtNQ.png)

```vb
_Fig. 2 Activación de parámetro DEFINICIONPROD_
```
Desplegar PRODUCTO -> ARTÍCULOS -> PROPIEDADES y accedemos al segundo parámetro.

____

![Configuración del sistema](../../../../docs_assets/images/ktUwtBkg8xLSErzhhP3HGO_Bp6UD61rRDQ.png)

```vb
_Fig. 3 Activación de parámetro STOCKPORPROPIEDADES_
```
Desplegar PRODUCTO -> ARTÍCULOS -> DEFINICIÓN DE PRODUCTO y accedemos al tercer parámetro.

____

![Configuración del sistema](../../../../docs_assets/images/y2W5kgd4eQfxvP6yNl-fM-kA_4s0cK8FtA.png)

```vb
_Fig. 4 Activación de parámetro USAR_COLORES_
```
Desplegar PRODUCTO -> ARTÍCULOS -> DEFINICIÓN DE PRODUCTO y accedemos al cuarto parámetro.

![Configuración del sistema](../../../../docs_assets/images/S4ToD167aXRpJWwWjcRcCWLBWciIP-ephw.png)

```vb
_Fig. 5 Activación de parámetro USAR_TALLAS_
```
Desplegar PRODUCTO -> ARTÍCULOS -> DEFINICIÓN DE PRODUCTO y accedemos al quinto parámetro.

![Configuración del sistema](../../../../docs_assets/images/0igyX0yhbCP82ftGLZGroRcu6WI4TT1d1Q.png)

```vb
_Fig. 6 Activación de parámetro USAR_TALLASYCOLORES_
```
### Alta de Artículos con propiedades

Para dar de alta un artículo con propiedades, se puede realizar como la cualquier otro artículo y se rellenará la información necesaria en la ficha del artículo.

![Configuración del sistema](../../../../docs_assets/images/cYo-MOlyeplUxpEr-fou55IAaSOorbaCMg.png)

```vb
_Fig. 7 Alta de artículo_
```
Se pasará a la pestaña Otras y se desplegará el combo Definición de producto. 

![Configuración del sistema](../../../../docs_assets/images/QB_as4fkGxsBqlET1ziuseauOFVa6YPHeg.png)

```vb
_Fig. 8 Combo Definición de producto_
```
En esta prueba se selecciona Tallas, con lo cual podremos agregar información relativa a las tallas.

![Configuración del sistema](../../../../docs_assets/images/OzMhcinkFJ6gnBCA161zfPQPxu-KgehC0w.png)

```vb
_Fig. 9 Definición de producto Tallas_
```
Automáticamente podemos observar que se activa una nueva pestaña PROPIEDADES, donde podremos introducir las propiedades que hayamos seleccionado en el combo anterior.

![Configuración del sistema](../../../../docs_assets/images/NugdlhJREAJ5GXtkQvAITeM-SiIMx3mAZQ.png)

```vb
_Fig. 10 Pestaña Propiedades activada_
```
### Pivotar propiedades

Cuando introducimos un artículo con propiedades (talla, color o talla y color) en un documento de venta o compra. Cuando estemos en el campo cantidad, se abrirá automáticamente la pantalla de configuración de propiedades.

![Configuración del sistema](../../../../docs_assets/images/xEYz3w30l63VIDWDyIu5-c2glhZLfipKsg.png)

```vb
_Fig. 11 Ventana configuración de propiedades_
```
En la parte inferior derecha se encuentra el botón CAMBIAR PIVOTE que nos dará las opciones por las que podemos pivotar. Si cambiamos a Talla o color visualizaremos como pivota la tabla.

![Configuración del sistema](../../../../docs_assets/images/N_2896Evmh6EHBrZyfMvdwdomMMbyy0URQ.png)

```vb
_Fig. 12 Combo Cambiar Pivote_
```
Se puede definir por qué parámetro talla o color se va a pivotar por defecto, esto se configura haciendo una nueva búsqueda por definición de producto y en cualquiera de los registros haciendo click dos veces, visualizaremos que hay un campo que se llama “Pivotar por”, si indicamos talla se queda definido así y la anterior pantalla siempre saldrá con la talla pivotada.

![Configuración del sistema](../../../../docs_assets/images/ssLfEAJS6Y6sC97ADo8sLXMGKOoPeWuGkw.png)