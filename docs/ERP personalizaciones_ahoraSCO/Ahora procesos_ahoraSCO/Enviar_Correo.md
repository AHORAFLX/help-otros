# Enviar_Correo

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraAsistentes</p></td><td><p>Asistentes</p></td><td><p>Enviar_Correo</p></td></tr></tbody></table>

 

Implementación:
    
    
```vb
Public Sub Enviar_Correo(
aCn As Conexion,
aPrevisualizar As Boolean,
aUsuario As String,
Optional aAsunto As String,
Optional aDetalle As String,
Optional aArchivo As String,
Optional aRutaArchivo As String,
Optional aCopia As String,
Optional aCopiaOculta As String)
```
Descripción:

Envío de correos electrónicos. Permite enviar también links o documentos por adjuntos.

Ejemplo de uso:
    
    
```vb
lEmail = "pruebas@acme.com"
lAsunto = "Asunto de prueba"
lTexto = "Texto de prueba"
gCn.AhoraProceso "Enviar_Correo", False, gCn, True,
lEmail, lAsunto, lTexto
```