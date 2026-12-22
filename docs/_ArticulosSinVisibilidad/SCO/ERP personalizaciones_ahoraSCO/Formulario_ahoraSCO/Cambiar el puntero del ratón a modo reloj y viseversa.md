# Cambiar el puntero del ratón a modo reloj y viseversa

###

### Formularios

Instrucción para cambiar el puntero del ratón para indicar al usuario que el sistema está trabajando.

```text
gCn.Obj.HourglassAll(true)
gCn.Obj.HourglassAll(False)
```
[](http://videos.ahora.es/ScriptSamples#112)

Ver código ejemplo

```vb
--Exportar datos de una consulta SQL  a Microsoft Excel
Sub ImprimeExcelCESCE (aSql)
 Dim lConn 'As Connection
 Dim lRS 'As Recordset
 Dim lOExcel 'As Object
 Dim lOBook 'As Object
 Dim lOSheet 'As Object
 Dim lCont 'As Long

 On Error Resume Next
 'Create a new workbook in Excel
 gCn.Obj.HourglassAll(True)
 Set lOExcel = CreateObject("Excel.Application")

 If lOExcel Is Nothing Then
 MsgBox "Instale Microsoft Excel", vbExclamation,"¡Atención!"
 gCn.Obj.HourglassAll(False)
 Exit Sub
 End If

 Set lRS = gcn.OpenResultset(CStr(aSql))
 Set lOBook = lOExcel.Workbooks.Add
 Set lOSheet = lOBook.Worksheets(1)
 lOExcel.Visible = False
 'Pasar las cabeceras
 For lCont = 1 To lRS.campos.Count
 lOSheet.Cells(1, lCont).Value = lRS.campos(lCont - 1).Name
 Next

 'Transfer the data to Excel
 i=2
 While Not lRs.EOF
 For lCont = 1 To lRS.campos.Count
 lOSheet.Cells(i,lcont ).Value=lrs(lcont-1).Value
 Next
 I = i+1
 lrs.movenext
 Wend
 'lOSheet.Cells(2, 1).CopyFromRecordset lRS
 lOExcel.Visible = True
 Set lRS = Nothing
 gCn.Obj.HourglassAll(False)
 'Set ExportarExcel = lOBook
 MsgBox "Proceso terminado" , vbInformation , "Exportar a Excel"
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano

[](Cambiar%20el%20puntero%20del%20ratón%20a%20modo%20reloj%20y%20viseversa.md "Teclas de acceso rápido")