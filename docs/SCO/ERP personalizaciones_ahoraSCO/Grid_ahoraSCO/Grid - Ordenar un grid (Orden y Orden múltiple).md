# Grid - Ordenar un grid (Orden y Orden múltiple)

### Control Grid

Con la propiedad "Orden", podemos ordenar el grid, de la misma manera que haría el usuario haciendo click en la cabecera de la columna.
Para ordenar por varios campos utilizaremos la propiedad "OrdenMultiple"

Ver código ejemplo

```vb
'Orden por una columna
Sub Show()
     ...
     gform.controls("grdLineas").Orden = "Precio_Euro"
End Sub

'Orden múltiple
Sub Show()
     ...
     gform.controls("grdLineas").OrdenMultiple = "IdArticulo Asc, Precio_Euro Desc"
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano