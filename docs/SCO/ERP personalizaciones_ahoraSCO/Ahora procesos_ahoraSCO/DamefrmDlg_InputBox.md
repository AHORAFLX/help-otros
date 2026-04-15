# DamefrmDlg_InputBox

####   

  

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraAsistentes</p></td><td><p>Asistentes</p></td><td><p>DamefrmDlg_InputBox</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Public Function DamefrmDlg_InputBox() As Object
Set DamefrmDlg_InputBox = New frmDlg_InputBox
    End Function
```

Descripción:

Abre un formulario al estilo InputBox:

```vb
Public Function CargaDevuelve(
ByRef aVarDEVUELVE As Variant,
aPrompt As String,
Optional aTitulo,
Optional aTipoPermitido As eTipos = eVariant,
Optional aResIcon As Long = eicoahora)
As Boolean
```