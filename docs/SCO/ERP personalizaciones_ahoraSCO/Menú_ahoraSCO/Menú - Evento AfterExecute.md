# Menú - Evento AfterExecute

### Control Menú

Evento que se lanza después de las acciones estándar de ejecución de un ítem del menú.  
  
Útil para hacer operaciones adicionales a las que se han hecho, o, si el ítem ha sido creado mediante código, para establecer su funcionalidad.


```vb
Sub Menu_AfterExecute(aMenu, aMenuItem)
If aMenuItem.Name = "nombreItem" Then 
...
End If 
End Sub
```


##### Autor: Pablo Pellicer