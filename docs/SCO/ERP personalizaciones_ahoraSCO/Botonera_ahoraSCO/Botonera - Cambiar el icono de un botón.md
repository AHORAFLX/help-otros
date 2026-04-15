# Botonera - Cambiar el icono de un botón

###

### Control Botonera

Cambiar el icono de un botón.
Set gform.Botonera.Boton("IdBoton").picture = Picture ' gcn.DameIcono (123)
Podemos acceder a la propiedad picture del item de la botonera y asignarle un icono del repositorio de iconos. Si se necesita una imagen que no está en el estándar, se puede añadir más iconos desde el apartado Iconos en el Admon.

Ver código ejemplo

```vb
'Este ejemplo explica cómo se cambia el icono del botón de notas y el color de letra del encabezado del cliente, cuando tiene notas asociadas.

Sub Show()
     if gcn.Eobjeto.ObjGlobal.TieneNotas then
         gForm.Controls("EComerciales").Forecolor = vbred
         gForm.Controls("EObjeto").Forecolor = vbred
         gForm.Controls("EEConomicos").Forecolor =vbred
         Set gform.Botonera.Boton("botNotas").picture = gcn.DameIcono (123)
     End if
End Sub
```
##### Autor: Daniel Ernesto Lutz Llano