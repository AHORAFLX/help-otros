# TextBox - Cambiar el color del control

###

### Control Text Box

Personalizar los colores del control texto.
Para ello necesitamos indicar las propiedades de color y estilo que queramos, y además indicar que no queremos que el control se pinte de acuerdo al estilo establecido por el usuario.
BackColor: Color de fondo (acepta variables de color de visual basic como VbRed, VbYellow, etc)
ForeColor: Color de texto
Colorea: Boolean

Ver código ejemplo

```vb
'En ficha de cliente:

Sub Show()
     gForm.Controls("Cliente").backColor=vbred
     gForm.Controls("Cliente").ForeColor=vbYellow
     gForm.Controls("Cliente").colorea = False
     gForm.Controls("IdMotivoBloqueo").backColor=vbblue
     gForm.Controls("IdMotivoBloqueo").colorea=False
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano