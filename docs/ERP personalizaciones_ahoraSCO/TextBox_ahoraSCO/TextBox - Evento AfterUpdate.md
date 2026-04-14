# TextBox - Evento AfterUpdate

### 

### Control Text Box

Evento que salta tras cambiar el contenido del campo de texto.  
  
Útil para hacer comprobaciones, o actuar en consecuencia del contenido.
  

```vb
Sub Text_AfterUpdate(aTexto)

 If aTexto.Name = "nombreTextbox" Then

 ...

 End if  
End Sub
```
#####   

##### Autor: Pablo Pellicer