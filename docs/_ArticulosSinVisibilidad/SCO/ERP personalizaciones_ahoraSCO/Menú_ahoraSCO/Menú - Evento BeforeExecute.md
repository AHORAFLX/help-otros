# Menú - Evento BeforeExecute

### Control Menú

Evento que se lanza antes de la ejecución estándar de un ítem de menú.  
  
Útil para preparar la ejecución, o impedirla (con aCancel=True) si no conviene.


```vb
Sub Menu_BeforeExecute(aMenu, aMenuItem, aCancel)
If aMenuItem.Name = "nombreItem" Then 
...
End If
End Sub
```


##### Autor: Pablo Pellicer