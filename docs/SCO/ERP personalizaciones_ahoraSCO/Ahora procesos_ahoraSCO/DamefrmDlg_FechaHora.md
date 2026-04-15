# DamefrmDlg_FechaHora

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraAsistentes</p></td><td><p>Asistentes</p></td><td><p>DamefrmDlg_FechaHora</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Public Function DamefrmDlg_FechaHora() As Object
Set DamefrmDlg_FechaHora = New frmDlg_FechaHora
    End Function

Descripción:
```
Abre un formulario que permite introducir fecha y hora, se recupera mediante la función Carga:
    
    
```vb
Public Function Carga(\naFecha As Variant, Ahora As String,\nOptional aPropietario As Object) As Boolean\nPublic Function Fecha() As Date\nFecha = pFecha\nEnd Function\nPublic Function Hora() As String\nHora = pHora\nEnd Function\nPublic Property Get NombreForm() As String\nNombreForm = pNombreForm\nEnd Property\nPublic Property Let NombreForm(aNombreForm As String)\npNombreForm = aNombreForm\nEnd Property
```
Ejemplo de uso:
    
    

```vb
Set lFrm = gCn.AhoraProceso("DamefrmDlg_FechaHora",False)
    If lFrm.Carga("","") Then
    lFechaInicio = lFrm.Fecha
    lHoraInicio = lFrm.hora
    End If
```