# Objetos - SHOW () Muestra el formulario correspondiente al objeto/Colección

###

### Manipular objetos

Una vez hemos obtenido un objeto, podemos mostrar el formulario que permite visualizarlo con este código.
Invoca la rutina show del objeto iitem del sistema.

Objeto
show [frmPropietario As Object = nothing],[ventanaNueva As Boolean=False], [Modal As Boolean=False]

Colecciones
Show( Optional Propietario As Object, Optional ventanaNueva As Boolean = False, Optional AlwaysListacol As Boolean = False)

[](http://videos.ahora.es/ScriptSamples#68)

Ver código ejemplo

```vb
'abrir el formulario por defecto del objeto pedido
Set lObj = gcn.obj.dameobjeto ("Pedidos", "Where IdPedido=1")
lObj.show

'abrirlo en nueva ventana
Set lObj = gcn.obj.dameobjeto ("Pedidos", "Where IdPedido=1")
lObj.show ,true

'abrirlo de forma modal (requiere formulario padre diferente al formulario principal (gcn.sesion.mainform))
'este ejemplo funcionará desde script de pantalla
Set lObj = gcn.obj.dameobjeto ("Pedidos", "Where IdPedido=1")
lObj.show gform,true,true

'Caso de frmColecciones
Set lcol = gcn.Obj.damecoleccion("Clientes", "Where IdTipoOtro=7")
lcol.show gcn.sesion.mainform,True,True
```
#####

##### Autor: Daniel Ernesto Lutz Llano