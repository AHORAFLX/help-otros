# FAQ - TPV - No está definida la ruta de los ficheros.

El mensaje "No está definida la ruta de los ficheros" que aparece al imprimir desde AHORA TPV cualquier documento de tipo RPT (Crystal) es consecuencia de no tener configurado debidamente el parámetro PATHFICHEROS.

  

Puesto que la TPV no utiliza Crystal directamente, el encargado de la generación del PDF es AHORA Servicio , siendo AHORA API la que posteriormente sirve el PDF generado a la TPV para su impresión por la impresora definida en Cajas_Listados.

  

Esto supone, por tanto, que ambos módulos (Servicio y API) deben de tener acceso de lectura y escritura a la ruta establecida en PATHFICHEROS. Por defecto, el usuario con el que se ejecuta ambos servicios no tiene permisos de acceso a recursos de red, por tanto es posible que requiera modificarse el mismo desde la herramienta de servicios de Windows.