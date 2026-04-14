# Grid - Eventos AfterUpdate/AfterDelete

### 

### Control Grid

Eventos disparados tras actualizar o borrar una línea.  
  
Pueen ser útiles para realizar acciones dependientes de los cambios realizados en la grid, como calcular campos derivados a partir de los valores de la grid.

  

Ver código ejemplo

  

```vb
'Para Activar este evento hay que configurar la grid. Poner en el sub Initialize por ejemplo: gForm.grdLineas.ActivarScripts = True  
Sub Grid_AfterUpdate(aGrid)
...  
End Sub

Sub Grid_AfterDelete(aGrid)
...  
End Sub
```
##### Autor: Pablo Pellicer