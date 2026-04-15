# Como se identifica una factura en el SII

Todo registro presentado tiene una clave única compuesta por los siguientes campos :

  

\- NIF Emisor

\- Número de Serie de Factura

\- Fecha de Expedición 

  

Si desde el ERP se alteran alguno de estos tres valores, no se podrá enviar una modificación de la factura en cuestión al SII , ya que Hacienda nos devolvería el mensaje 'Error 3002: No existe el registro' al no encontrar una factura que coincida.

  

Si se desea reutilizar o volver a presentar un registro con alguno de estos valores debe modificar alguno de los restantes, hay que tener en cuenta que los registros anulados también están dados de alta en el sistema, y por tanto se rechazarán por duplicados si vuelve a presentar un registro con la misma identificación.