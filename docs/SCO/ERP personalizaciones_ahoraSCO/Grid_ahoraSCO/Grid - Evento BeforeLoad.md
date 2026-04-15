# Grid - Evento BeforeLoad

Control Grid

  

Evento que salta ANTES de cargar la grid.  
  
Puede ser útil para realizar modificaciones a la grid de antemano, como añadir columnas o cambiar su origen.

  

Ver código ejemplo

```vb
Sub Grid_BeforeLoad(aGrid)
If agrid.Name = "NombreGrid" Then
...
End If  
End Sub
```
##### Autor: Pablo Pellicer