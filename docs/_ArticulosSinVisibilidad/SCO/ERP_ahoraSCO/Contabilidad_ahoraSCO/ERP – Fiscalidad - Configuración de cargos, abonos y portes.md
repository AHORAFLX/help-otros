# ERP – Fiscalidad - Configuración de cargos, abonos y portes

Cuando trabajamos con operaciones fiscales, al actualizar una factura (de compra o de venta) podemos tener dos líneas en el libro de IVA al IVA 21% (o cualquier otro), líneas de factura al 21 % y cargos, abonos o portes al 21 %.

Para configurar cargos, abonos y portes se requieren dos pasos.

1\. La primera configuración (existente desde versiones anteriores a la 4.4.2000) pasa por definir a qué IVA se imputa cada uno de los conceptos (cargo, abonos, portes, ajustes ...). Como al introducir las operaciones fiscales es posible tener dos líneas en el libro de IVA al 21% (bienes 21% y servicios al 21%.), se ha creado una nueva configuración para indicar, en caso de existir dos líneas al 21%, a qué operación fiscal imputar el coste.

Desde una factura de cliente y también desde una de proveedor, acceder al menú Mantenimientos Cargos y abonos:

![](../../../../docs_assets/images/QddtfO_QXpDWhdaPM1NUgJHZM-8SIyZI9w.png)

  

En el caso del ejemplo de captura de pantalla la configuración es incorrecta puesto que todos los tipos de Cargos utilizados deben tener indicado un IdIva, además de las cuentas donde se imputaran los gastos.

  
2\. En la segunda parte es necesario revisar la relación de las operaciones fiscales con los CAP (cargos, abonos y portes) y es accesible desde el formulario anterior, menú, mantenimientos:

![](../../../../docs_assets/images/B9aRJw9p-sRq0MLe65hdBSQPrkE5pWYwMA.png)

  

  

![](../../../../docs_assets/images/lgUt5Olh_P2Qjcgs42AirTVEjdKFPNlKtQ.png)

En este formulario de mantenimientos se guarda la relación entre el IdIva y la operación fiscal a la que se va a imputar el Cargo. Es decir, tal y como se ha comentado anteriormente, podemos tener varias líneas para el mismo IVA, en cuyo caso el sistema tiene que ser capaz de diferenciar en qué operación fiscal tiene que imputar ese cargo.