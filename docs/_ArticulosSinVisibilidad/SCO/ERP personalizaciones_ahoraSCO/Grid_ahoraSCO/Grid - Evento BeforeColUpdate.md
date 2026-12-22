# Grid - Evento BeforeColUpdate

### Control Grid

  

Evento que se lanza antes de actualizar el contenido de una columna mientras editamos una fila.  
  
Puede ser útil para establecer un valor predeterminado, o impedir (poniendo aCancel=True) editar una casilla hasta que se cumplan ciertos requisitos.

  

Ver código ejemplo

```vb
Sub Grid_BeforeColUpdate(aGrid,aColIndex,aOldValue,aCancel)

If agrid.Name = "NombreTabla" And aColIndex = agrid.colindex("NombreColumna") Then
...
End If  
End Sub
```
#####   

##### Autor: Pablo Pellicer