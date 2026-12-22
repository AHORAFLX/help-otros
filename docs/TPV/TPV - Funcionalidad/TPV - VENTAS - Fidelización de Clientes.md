# TPV - VENTAS - Fidelización de Clientes

Si vas a aplicar descuentos y ofertas a clientes para fidelizarlos, el sistema debe utilizar un código de fidelización asociado a un cliente para buscar sus pedidos y calcular las ofertas personalizadas.

  
![](../../docs_assets/images/AA4d7xd0Dyj8mdhpf1ZEWtgN6vWlvVNwJg.png)

  

  

    
    
    NOTA
    Si quieres activar esta funcionalidad y tienes permisos de administrador, consulta el artículo [TPV - Parámetros - Fidelización de Clientes](../TPV%20-%20Configuración%20y%20parámetros/TPV%20-%20Parámetros%20-%20Fidelización%20de%20Clientes.md)

  

  

La fidelización en AHORA TPV consiste en la posibilidad de informar un código en los tickets de ventas. Este código, que será cualquier tipo de cadena que el cliente decida utilizar para identificar esa fidelización, se pedirá en el momento del cobro y se propagará al pedido resultante.

  

Es decir, no hay ningún tipo de programación estándar que, usando dicho código, aplique o desarrolle una lógica de descuentos o promociones. Toda la funcionalidad que se requiera al respecto será de obligatoria personalización tanto en el ERP como en la TPV por parte del implantador. Ya sea el mantenimiento de los códigos de fidelización, la asignación de estos a los clientes, o los recálculos asociados al uso del mismo, debe ser desarrollado al completo en el momento de la implantación. La TPV sólo permite pedir y asociar un código al pedido.

  

  

Para aplicar el código de fidelización en la venta, se realiza un ticket y se pulsa cobrar.

  

![](../../docs_assets/images/10LIQxgb77ZYGXLmvVV36h8RwdIdkfvjMA.png)Desde la ventana de cobro, este código aparece en todas las formas de pago que se encuentren asociadas a la caja. Se introduce el código y se procede al cobro habitual.

  

![](../../docs_assets/images/LEjSaa42EGOPGULvOjg6jPuIaCAmLEvYPA.png)

  

    
    
    NOTA :
    También se permite modificar el código de fidelización al recuperar y cambiar la forma de pago del mismo.