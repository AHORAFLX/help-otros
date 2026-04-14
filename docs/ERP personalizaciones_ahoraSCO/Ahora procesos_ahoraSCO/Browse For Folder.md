# Browse For Folder

###   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraAsistentes</p></td><td><p>Asistentes</p></td><td><p>BrowseForFolder</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Public Function BrowseForFolder( aPropietario As Object, aTitulo As String, aStartDir As String) As String
```
Descripción:

Permite seleccionar una carpeta.

Ejemplo de uso:

  

    
    

```vb
Dim lPath As String Dim lRet As Variant Static lStartDir As String   lStartDir = "c:\" lPath = gCn.AhoraProceso ("BrowseForFolder", lRet, Me, "Selecciona carpeta", lStartDir)
```