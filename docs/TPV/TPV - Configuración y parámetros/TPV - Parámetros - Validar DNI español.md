# TPV - Parámetros - Validar DNI español

Desde la versión 4.4.2300.43 al dar de alta un cliente o contacto, es posible validar si el DNI o documento de identificación es español. 

  

Para ello se dispone de un parámetro NIF_NACIONAL_COMPROBAR en la base de datos, en caso de estar ACTIVADO (ON) Indica que no dejará dar de alta un cliente o proveedor nacional si el NIF introducido no es correcto. En AHORA TPV se comprueba el país y la longitud del numero de documento.

  

En caso de ser erróneo el sistema lo indica mediante el siguiente mensaje.

  

![](../../docs_assets/images/v3KnVbSrzu4K_WHj903klzMOHBbro5CMeQ.png)

  

Con el parámetro activado si se desea dar de alta un cliente por ejemplo Francés, tan solo se debe indicar el país de procedencia y el sistema lo valida sin problema. ![](../../docs_assets/images/TxfbWad9_hBDxzR69j_cw-gQpySIiAqUtw.png)

  

Si no se quiere realizar ningún tipo de validación, se debe desactivar el parámetro NIF_NACIONAL_COMPROBAR.