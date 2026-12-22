# Grid - Evento MenuAfterExecute

### 

### Control Grid

Lanzado TRAS ejecutar la acción de un menú de la grid. Útil para actuar en consecuencia al menú ejecutado: tratar los cambios realizados, o definirlos si se trata de un menú definido por código.

  

Ver código ejemplo


```vb
'Para Activar este evento hay que configurar la grid. Poner en el sub Initialize por ejemplo: gForm.grdLineas.ActivarScripts = True  
Sub Grid_MenuAfterExecute(aGrid,aMenuItem)
If aGrid.Name="nombreGrid" Then
If aMenuItem.Name="nombreMenu" Then
...
End If
End If 
End Sub
```

##### Autor: Pablo Pellicer