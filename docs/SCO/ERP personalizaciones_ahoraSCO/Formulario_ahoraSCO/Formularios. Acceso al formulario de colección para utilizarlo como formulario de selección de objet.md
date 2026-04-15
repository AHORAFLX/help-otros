# Formularios. Acceso al formulario de colección para utilizarlo como formulario de selección de objeto

###

### Formularios

Ofrecer a los usuarios un formulario de selección de objeto

[](http://videos.ahora.es/ScriptSamples#124)

Ver código ejemplo

```vb
Sub Main()

 frmAux.Descargar 'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO.
      Set lForm = gCn.AhoraProceso("DamefrmListacol", False)
      Set lObjeto = lForm.Seleccionar(gcn.Obj.damecoleccion ("Clientes","where 1 = 1"))
      MsgBox lobjeto.propiedades ("IdCliente")
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano