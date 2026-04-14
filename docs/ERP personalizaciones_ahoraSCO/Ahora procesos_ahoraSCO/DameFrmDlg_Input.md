# DameFrmDlg_Input

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraAsistentes</p></td><td><p>Asistentes</p></td><td><p>DameZoom</p></td></tr></tbody></table>

 

  

  

Implementación:
    
    
```vb
Function DameZoom(aCn As Conexion) As Object
```
Descripción:

Abre el formulario que permite ampliar la visión y edición de datos. El formulario dispone de estas funciones públicas:
    
    
```vb
Public Sub Ver\n(ControlTexto As Control, Optional ReadOnly As Boolean = False,\nOptional MaxLen As Integer, Optional aParent As Object = Nothing)\nPublic Sub Ver2\n(Texto As String, Optional MaxLen As Integer,\nOptional ReadOnly As Boolean = True,\nOptional aParent As Object = Nothing)\nPublic Function Carga\n(aCaption As String, Optional aTexto As String,\nOptional aParent As Object = Nothing) As String\nPublic Function CargaNotasClientesProveedores\n(aCaption As String, aCancelar As Boolean,\nOptional aLocked As Boolean = False,\nOptional aParent As Object = Nothing,\nOptional aModal As Boolean = True) As String\nProperty Get BotonPulsado() As eBotonesMant
```
Ejemplo de uso: editar de forma ampliada un valor de una celda de una grid.
    
    
```vb
Sub Grid_MenuBeforeExecute( aGrid, aMenuItem, aCancel)
If aMenuItem.Name = "mnuGridZoom" Then
Dim lFrm
Dim lTexto
Set lFrm = gCn.AhoraProceso("DameZoom", False, gCn)
    lFrm.txtZoom.Locked = aGrid.grid.Columns(aGrid.Grid.Col).Locked
    lTexto = lFrm.Carga(aGrid.Grid.Columns(aGrid.Grid.Col).Caption,
    aGrid.Grid.Columns(aGrid.Grid.Col).Text)
    If lFrm.BotonPulsado <> 2 Then 'eBotMant_Cancelar
    aGrid.SetValue aGrid.Grid.Columns(aGrid.Grid.Col).DataField,
    CStr(lTexto)
    End If
    End If
```