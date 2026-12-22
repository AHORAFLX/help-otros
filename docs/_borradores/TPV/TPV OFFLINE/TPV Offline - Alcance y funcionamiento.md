# TPV Offline - Alcance y funcionamiento

AHORA TPV Offline requiere de tres elementos básicos para su correcto funcionamiento:

  * Base de Datos: una base de datos central y una o varias bases de datos locales a cada TPV o delegación. La base de datos de delegación (tiendas) debería ser una base de datos vacía de la misma versión que la base de datos Central. Es el proceso de sincronización la que traspasará los datos necesarios. 
  * AHORA Servicio: un servicio por cada base de datos que vaya a intervenir en el proceso de comunicación
  * AHORA API: un api por cada base de datos que vaya a intervenir en el proceso de comunicación.

Todos los módulos comentados están incluidos y se despliegan de forma rápida y sencilla desde AHORA asistente de Instalación

La configuración recomendable es la instalación de la base de datos, el servicio y la API de tienda en un servidor con capacidad suficiente para gestionar la conexión de varias TPV, no obstante, existe la posibilidad de instalar dicha base de datos en el mismo equipo de la TPV.

  

En la configuración recomendada, todas las TPV’s de la misma Tienda (delegación) se conectarán a una única API Offline.

En la configuración monopuesto existirán tantas bases de datos, servicios y API’s como equipos con TPV, siendo necesario que este equipo sea lo suficientemente potente como para trabajar sin pérdidas de rendimiento con los tres módulos, además de necesitar definir cada una de las TPV como una delegación diferente.

  

El alcance y funcionamiento podemos visualizarlo a través de la siguiente infografía.

![](../../../docs_assets/images/Mox5fvooQIcL2EYVTZL8jabwTF5jtfaMsQ.png)