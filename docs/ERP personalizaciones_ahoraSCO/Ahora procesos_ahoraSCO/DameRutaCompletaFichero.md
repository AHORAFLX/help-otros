# DameRutaCompletaFichero

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraDoc</p></td><td><p>DocRutinas</p></td><td><p>DameRutaCompletaFichero</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Public Function DameRutaCompletaFichero(
aNombreFichero As String,
Optional aValidar As Boolean = True) As String
```
Descripción:

Proporciona la ruta completa de ubicación física de un fichero. Dependiendo del parámetro de configuración del sistema GESTION_DOCUMENTAL_IIS, utiliza el parámetro del sistema PATHFICHEROS_LOCAL_IIS o el parámetro del sistema PATHFICHEROS

Ejemplo de uso:
    
    

```vb
Dim lFichero As String
    lFichero = gCn.DameValorCampo("SELECT Documento FROM " & _
    "Documentos_Documento_CEESI WHERE Id=1")
    lFichero = gCn.AhoraProceso("DameRutaCompletaFichero", False, lFichero)
    msgbox lFichero
```