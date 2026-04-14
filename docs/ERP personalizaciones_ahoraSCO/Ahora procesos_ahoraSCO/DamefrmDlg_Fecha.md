# DamefrmDlg_Fecha

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraAsistentes</p></td><td><p>Asistentes</p></td><td><p>DamefrmDlg_Fecha</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Public Function DamefrmDlg_Fecha() As Object
Set DamefrmDlg_Fecha = New frmDlg_Fecha
    End Function

Descripción:
```
Abre un formulario que permite introducir una fecha, se recupera mediante la función Ver:
    
    
```vb
Public Function Ver(\nOptional aFecha As Variant,\nOptional aMsg As String,\nOptional aTop As Boolean = True)\nAs Variant
```
Ejemplo de uso:
    
    

```vb
Set lForm = gCn.AhoraProceso("DamefrmDlg_Fecha", False)
    lFecha = lForm.Ver(Date, "Introduzca la fecha del Pedido:")
    Set lForm = Nothing
    If lFecha = "" Or Not IsDate(lFecha) Then
    MsgBox   "ERROR. Debe introducir una fecha válida." , vbExclamation
    Exit Sub
    Else
    gCn.EjecutaStoreCol "pPers_ActualizarPedido", lFecha
    End If
```