# FAQ - Qlik Sense - Al integrar los CM en Techfun da error de pérdida de conexión

Al integrar los cuadros de mando como aplicación dentro de Techfun, puede salir un error de pérdida de conexión continuamente como el que vemos a continuación.

  

![](../../../docs_assets/images/kEm_F3tJdAU_SncacTgf-OfN3Xh51R-scA.png)

  

Para solucionarlo, nos dirigimos a la configuración del servidor (QMC) -> Virtual proxy

![](../../../docs_assets/images/QBwgqohTTIkIVsvP9_y-yIAntf69qY3DzQ.png)

  

En la configuración de propiedades -> Avanzada, establecemos el valor None en la sección SameSite attribute (https). 

Nos pediría reiniciar y avisa de que se producirá una desconexión a otros usuarios.

![](../../../docs_assets/images/l0a6L6q-TQsihQjr7KFqXdr0uScGkehWyw.png)

  

Una vez se ha reiniciado, nos dirigimos al ERP y verificamos que ya no nos sale el error que se presentaba al principio.