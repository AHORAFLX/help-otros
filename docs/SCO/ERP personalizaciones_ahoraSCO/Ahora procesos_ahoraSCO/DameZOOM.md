# DameZOOM

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraAsistentes</p></td><td><p>Asistentes</p></td><td><p>DameZoom</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Function DameZoom(aCn As Conexion) As Object
```
Descripción:

Abre el formulario que permite ampliar la visión de datos. El formulario dispone de estas funciones públicas:
    
    
```vb
Public Sub Ver\n(ControlTexto As Control, Optional ReadOnly As Boolean = False,\nOptional MaxLen As Integer, Optional aParent As Object = Nothing)\nPublic Sub Ver2\n(Texto As String, Optional MaxLen As Integer,\nOptional ReadOnly As Boolean = True,\nOptional aParent As Object = Nothing)\nPublic Function Carga\n(aCaption As String, Optional aTexto As String,\nOptional aParent As Object = Nothing) As String\nPublic Function CargaNotasClientesProveedores\n(aCaption As String, aCancelar As Boolean,\nOptional aLocked As Boolean = False,\nOptional aParent As Object = Nothing,\nOptional aModal As Boolean = True) As String\nProperty Get BotonPulsado() As eBotonesMant
```