# Grid - Eventos BeforeInsert / BeforeUpdate / BeforeDelete

### 

### Control Grid

Eventos que se ejecutan, respectivamente, antes de las inserciones, actualizaciones y borrados en la tabla. Permiten añadir funcionalidad, o cancelar la operación correspondiente (con aCancel=True).  
  

Ver código ejemplo

  

```vb
'Para Activar estos eventos hay que configurar la grid. Poner en el sub Initialize por ejemplo: gForm.grdLineas.ActivarScripts = True  

Sub Grid_BeforeInsert(aGrid,aCancel)
...  

End Sub
Sub Grid_BeforeUpdate(aGrid,aCancel)

...  

End Sub
Sub Grid_BeforeDelete(aGrid,aCancel)

...  

End Sub
```

##### Autor: Pablo Pellicer