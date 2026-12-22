# Grid - Establecer el foco en la grid y cambiar el aspecto de la línea con foco

###

### Control Grid

Al pulsar un botón del formulario, queremos que el foco del cursor se dirija a la primera columna del grid.
Útil para cuando queremos navegar en el grid con los cursores del teclado.

También podremos cambiar el aspecto del foco cuando seleccionamos un registro mediante la propiedad marqueeStyle. Útil para cuando establecemos una regla de color por línea y al seleccionar el registro no se ve el color configurado. Porque predomina el color del recordselector del grid.

Ver código ejemplo


```vb
'Este ejemplo se posiciona en el el grid cuando se pulsa el botón guardar.
'Con la condición de que no haya contenido en el grid
Sub Initialize()
     gform.Controls("Botonera").ActivarScripts = True
End Sub

Sub Botonera_AfterExecute(aBotonera, aBoton)
     If aboton.name = "botGuardar" Then
         Establecefoco
     End If
End Sub

Sub Establecefoco ()
     Dim g 'As AhoraOCX.cntGridUsuario
     Set g = gForm.Controls("NombreGrid")
     If g.rowcount = 0 Then
         g.Setfocus
         g.grid.bookmark = 1
         g.grid.col = 1
         g.grid.Row=1
     End If
End Sub

CAMBIAR ASPECTO DE LINEA CON FOCO
'Este ejemplo sirve para cambiar el aspecto de línea seleccionada
 Sub Initialize()
     gForm.Controls("grdLineas").activarscripts = True
End Sub

Sub Grid_AfterLoad(aGrid)
     If agrid.name = "grdLineas" Then
         agrid.Grid.Splits(0).marqueeStyle=1 ' para que el color el foco de la línea no tape el color establecido por configuración.
     End If
End Sub
```
##### Autor: Daniel Ernesto Lutz Llano