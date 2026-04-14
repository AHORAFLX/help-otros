# Crea Copia Doc

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraDoc</p></td><td><p>DocRutinas</p></td><td><p>CreaCopiaDoc</p></td></tr></tbody></table>

 

  

  

Implementación:
```vb
Public Function CreaCopiaDoc(
lDoc As Doc,
TipoObjeto As String,
IdDoc As Long,
Optional ObjPadre As Object = Nothing)
As Long
```
Descripción:

Copia documentos desde el espacio documental de un objeto hacia el de otro objeto.

Ejemplo de uso:
```vb
Public Sub CopiaDocumentosCabecera (aOferta As Oferta)
Dim lDoc As Object 'Doc
Dim lRdo As IRecordset
Dim lSQL As String
lSQL = "Select * FROM VDocumentos  WHERE (IdDocObjeto =" &
aOferta.Propiedades("IdDoc") & " AND Tabla='" &
SqlString(TypeName(aOferta), False) & "')"
Set lRdo = gCn.OpenResultset(lSQL)
While Not lRdo.EOF
Set lDoc = gObj.DameObjeto("Docs", "Where Id=" & lRdo!Id.Value)
If Not lDoc Is Nothing Then
gCn.AhoraProceso "CreaCopiaDoc", False,lDoc,CStr(TypeName(aOferta)),
CLng(Propiedades("IdDoc")),aOferta
End If
Set lDoc = Nothing
lRdo.MoveNext
Wend
lRdo.Cerrar
End Sub
```