# Imprime Report Sql

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraListados</p></td><td><p>RutinasList</p></td><td><p>ImprimeReportSql</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Sub ImprimeReportSql(
aSql As String,
Optional aColDescrip As Collection = Nothing,
Optional aColCamposAgrupar As Collection = Nothing,
Optional aTitulo As String,
Optional aColCampos As Collection,
Optional aColWidth As Collection,
Optional aObjeto As String)
```
Descripción:

Permite seleccionar informes de impresión ya creados e imprimirlos.

Ejemplo de uso:
    
    

```vb
Dim lCol As Collection
    Dim lColWidth As Collection
    Dim lColDescrip As Collection
    Set lColDescrip = New Collection
    Set lColWidth = New Collection
    gCn.AhoraProceso "ImprimeReportSql", False,
    pSQL, lColDescrip, lCol, pCol.Descripcion, , lColWidth,
    pCol.Propiedades("HijoDefecto")
```