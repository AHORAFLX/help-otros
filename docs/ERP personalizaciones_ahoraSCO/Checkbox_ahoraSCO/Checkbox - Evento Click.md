# Checkbox - Evento Click

### 

### Control CheckBox

  

Evento que salta al hacer click en un checkbox.  
  
Gracias a él es posible definir comportamientos que saltan al pulsar en él, y que acompañan al cambio de valor entre ON y OFF del checkbox. Por ejemplo, activar y desactivar opciones según el estado del Checkbox.

Ver código ejemplo

```vb
Sub Check_Click(aCheckBox)
If acheckbox.name = "NOMBRE_CHECKBOX" Then
If aCheckBox.Value = False Then 
...
Else 
...
End If
End If   
End Sub
```
##### Autor: Pablo Pellicer