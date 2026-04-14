# Script - Exportar a Excel

#### Scripts varios

Función para exportar de manera rápida y eficiente, el resultado de una sentencia SQL a una hoja de Excel.

[](http://videos.ahora.es/ScriptSamples#134)

Ver código ejemplo

```vb
Function PasarSqlAExcel(aColumnas, aFrom, aWhere, aFichero,aPagina)
--Gentileza de nuestro compañero de HISOFT, Álvaro Durá.
 Dim oExcel 'As Object
 Dim oBook 'As Object
 Dim oSheet 'As Object

 Set oExcel = CreateObject("Excel.Application")
 Set oBook = oExcel.Workbooks.Add
 Set oSheet = oBook.Worksheets(1)

 oSheet.Name = aPagina
 lSQL = "Select " & aColumnas & " From " & aFrom & " " & aWhere

 Dim oQryTable 'As Object
 Set oQryTable = oSheet.QueryTables.Add("OLEDB;" & gCn.ConnectionString, oSheet.Range("A1"), lSQL)

 oQryTable.Refresh False

 oBook.SaveAs aFichero, 18
 oBook.Close

 oExcel.Quit
 Set oExcel = Nothing
 PasarSqlAExcel = True

 Exit Function
End Function
```
#####

##### Autor: Daniel Ernesto Lutz Llano