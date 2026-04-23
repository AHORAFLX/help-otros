# Portal - Gestión de licencias versión 4.4.2100 o anterior

Este artículo se aplica a las versiónes 4.4.2100 o anteriores. Si nuestra versión es posterior a la versión 4.4.2100 se debe consultar el artículo publicado [aquí](https://ayuda.ahora.es/erp/2026.03/Producto%20-%20Versiones/Versi%C3%B3n%204.4.2100/HotFix%2022%20-%2016-09-2019/).

  

Desde el portal <https://sc.ahora.es/> y una vez tengamos la oportunidad creada y aceptada. Podremos acceder a la gestión/activación de licencias. 

  
![](../../../docs_assets/images/vWtjV7kJnqKKYM852hw0eQ2hgGZ_liKTXA.png)  

  

A continuación, se abrirá el siguiente formulario que tendrá que ser rellenado para generar la licencia.  
  

![](../../../docs_assets/images/wgswt6JhZIomofG_fSy-fX0Iglwghgugzw.png)

  

  * Uso: Uso que se le va a dar a la base de datos licenciada. Se tendrá que diferenciar si es una licencia para cliente final o es una licencia de uso interno, bien para hacer pruebas, demos, uso en nuestra implantación.
  * Partner: Partner a quien pertenece la operación potencial que se quiere licenciar. Viene cubierto por defecto.
  * Client: Nombre del cliente asociado a la operación que se quiere licenciar. Viene indicado por defecto.
  * Server name: Nombre de la instancia SQL donde se encuentra la base de datos.
  * Database name: Nombre de la base de datos a licenciar. En caso de tratarse un producto de *.NET tendrá que indicarse el nombre de la base de datos de configuración. 

  

OJO : el nombre de la base de datos se selecciona de una combo. Las bases de datos relacionadas con la operación se dan de alta desde su formulario. Ver imagen siguiente:  
  

![](../../../docs_assets/images/FMHtgZoaGK_NXmw9PA7WdD5fDDjC7B8G0w.png)

  

  

  * Product: Tipo de producto que se va a licenciar. Se ha definido previamente en la operación. CRM, ERP, etc. Las opciones que se mostrarán en el combo son aquellos que se hayan marcado en la operación. Ver imagen siguiente:

  

![](../../../docs_assets/images/kBM1nIJxKL_kZBPiBF6W6sE42yrh8AHv8w.png)

  * Users quantity: Número de usuarios que van a utilizar el producto a licenciar. Viene predefinido por la operación potencial, se relaciona un número de usuarios por producto. No se puede cambiar desde el asistente de generación de licencias. Es importante indicar la versión del proyecto.  
  

![](../../../docs_assets/images/lyZxEIbuRwTmDxd1lns9Ouc_FJwjr3SVvQ.png)

  * License number: Se muestra en función del producto. En caso de tratarse de una licencia para la plataforma de ERP, se debe indicar el código que se obtiene a través del ADMON. Si es una licencia para la plataforma del Framework, CRM o movilidad, se debe indicar el código del fichero de licencia.

  

  

Una vez completados todos los datos, se le dará a “Ejecutar” y se descargará la licencia (archivo de tipo lic.).

  

Si quieres saber cómo licencia las versiones posteriores, [consulta el artículo "Gestión de licencias versión 4.4.2200 o posterior."](Portal - Gestión de licencias versión 4.4.2200 o posterior.md)