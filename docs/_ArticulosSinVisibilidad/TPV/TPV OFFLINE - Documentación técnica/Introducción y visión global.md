# Introducción y visión global

Introducción

La presente guía pretende reunir toda la complejidad técnica asociada al entorno Offline, desde las tablas implicadas hasta los procedimientos, vistas y funciones necesarias para su correcto funcionamiento.

Es recomendable leer previamente la documentación funcional puesto que muchos de los conceptos sobre TPV Offline y comunicación se tratarán de una forma superficial en la presente documentación.

Visión global

Antes de entrar en detalle en las especificaciones técnicas del módulo de comunicación empleado en la TPV Offline, es necesario esbozar de una forma introductoria todos los elementos que intervienen en el mismo.

  1. AHORA API : es el elemento empleado en la comunicación entre la base de datos de Central y las diferentes bases de datos de tienda. Se instala desde AHORA Install y tiene su propia estructura de tablas y procesos que es recomendable conocer. Existe una documentación técnica sobre la API que no se ha publicado por motivos de seguridad, pero que se puede solicitar a fábrica.
  2. AHORA Servicio : es el servicio Windows que gestiona el envío y procesamiento de los mensajes generados en las diferentes bases de datos. Al igual que AHORA API , se instala desde AHORA Install y tiene sus tablas, procedimientos almacenados y vistas detallados en su respectivo documento de análisis técnico.
  3. Módulo de Comunicación : dentro del módulo de comunicación englobamos, tanto la interfaz de gestión incluida en Techfun, como las tablas y procesos específicos de comunicación entre bases de datos.

La secuencia de un proceso de comunicación, sin entrar en detalle, sería:

  1. Desde central se crea/modifica/borra un objeto incluido en el sistema de comunicación como, por ejemplo, un artículo.
  2. Se captura esta creación/modificación/borrado y se genera un mensaje en una tabla de mensajes.
  3. El servicio lee el mensaje y lo envía a la tienda destino con una consulta sobre la API de dicha tienda.
  4. La API se encarga de insertar este mensaje en la tabla de mensajes de entrada de la Tienda.
  5. El servicio de la tienda lee el mensaje de entrada y procesa la creación/modificación/borrado en la Tienda. En caso de error marca el mensaje como erróneo.
  6. Paralelamente, el servicio de Central está continuamente consultado el estado del mensaje que ha enviado hasta que la tienda le devuelve el estado de finalización o de error.

Esta secuencia es desde Central a Tienda, sin embargo, la comunicación es bidireccional gestionando el servicio de la tienda los envíos a central de las aperturas de caja, cobros de tickets, entradas y salidas en caja y cierres de cajas.

  

![](../../../docs_assets/images/Bh6HB5pnz7h3GQtiVVV0IA4nWhcPydHV3A.png)