# Mensaje 'Error en el script de la página'

Si en el ERP al utilizar el panel de inicio aparece un mensaje el cual indica 'Error en el script de la página'.

  

Lo primero que hay que revisar es si se ha configurado correctamente la cadena de conexión a la base de datos en el fichero de configuración del panel de inicio. Se ha de comprobar que la instancia, base de datos, usuario y contraseña son correctos.

  

![](../../../docs_assets/images/HtvXPWIN5nsn8oCOulG2hZwA1180x-pxyg.png)

  

Este fichero lo podemos encontrar en la máquina en cuyo IIS se instaló el Panel de Inicio, se ha de revisar el fichero "C:\inetpub\wwwahora\<NOMBREBD>\web.config" si se instaló mediante AHORA INSTALL, o "C:\inetpub\wwwroot\<NOMBREAPLICACION>\web.config" si se instaló manualmente. 

  

Si tenemos claro que lo anterior está correcto, entonces se puede comprobar también lo que indicamos a continuación.

  

Este mensaje puede aparecer si no está añadida la dirección del panel de inicio en los sitios de confianza de Windows.

  

![](../../../docs_assets/images/P5VBCJMaAkfrKUA0tai-blT0L27xnX2wHg.png)

  

  

Para poder solventar este caso, hay que realizar los siguientes pasos:

  

1\. Acceder a 'Opciones de Internet'.

2\. Acceder a la pestaña 'Seguridad', seleccionar 'Sitios de confianza' y luego pulsar en 'Sitios'.

3\. Agregar la dirección del panel de inicio de la siguiente manera 'direccionpanelinicio/*' y pulsar en agregar. Luego cerrar la ventana 3.

4\. Pulsar en aceptar y acceder al ERP de nuevo para verificar que esto no ocurre.

  

Este procedimiento tiene que ser aplicado en los equipos donde estén afectados por el mensaje y en el servidor.

  

![](../../../docs_assets/images/XQ00trTN9amBA828CPZKvUN4uIU0gnZRPQ.png)