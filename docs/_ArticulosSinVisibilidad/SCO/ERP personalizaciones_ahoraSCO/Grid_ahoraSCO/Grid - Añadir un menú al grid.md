# Grid - Añadir un menú al grid

###

### Control Grid

Añade un menú al grid.
A diferencia de los menús de formulario (que se puede añadir mediante código o un registro en la tabla ahora_menus), los menús de grids sólo se pueden añadir desde código.
Para capturar el evento click del botón, debemos activar la captura de eventos del grid y programar el evento de la grid.
Definición:
CONTROLGRID.menuitemadd "Caption","Name",[Tipo As eTipo_Menu=0],[padre As string],[nuevoGrupo As Boolean=False],[checked As Boolean = False],[ResIdIcono]

Devuelve el elemento creado, o sea que lo podemos instanciar en la propia creación y asignarlo a una variable
Set lVar = CONTROLGRID.menuitemadd ("Mi menú","Pers_mnuName",0 )

Para volver a capturar el control, accedemos mediante la función menuItem que nos da la colección de elementos del menú:
Ejemplo:
ControlGrid.menuItem ("Pers_mnuName").enabled = false

Ver código ejemplo

```vb
Sub show ()
     with gform.controls ("grdLineas")
         .menuitemadd "Mi nuevo menú", "pers_mnuNuevo"
         .activarscripts=true
     end with
End Sub

Sub Grid_MenuAfterExecute(aGrid,aMenuItem)
     If agrid.name = "grdLineas" Then
         If amenuitem.name = "pers_mnuNuevo" Then
             MsgBox "Hola"
         End If
     End If
End Sub

--Ejemplo de creación de menú y acceso a las propiedades enabled
Sub Show()
     With gForm.Controls("grdLineas").menuitemadd ("Caption","mnuName",0)
         .enabled = False
     End With

     gcn.obj.showmsgbox gForm.Controls("grdLineas").menuitem("mnuName").name
     gForm.Controls("grdLineas").menuitem("mnuName").enabled = true
End Sub
```
##### Autor: Daniel Ernesto Lutz Llano

[](Grid%20-%20Añadir%20un%20menú%20al%20grid.md "Teclas de acceso rápido")