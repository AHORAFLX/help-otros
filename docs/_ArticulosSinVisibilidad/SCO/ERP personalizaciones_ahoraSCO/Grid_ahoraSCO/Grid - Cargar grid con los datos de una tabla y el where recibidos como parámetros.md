# Grid - Cargar grid con los datos de una tabla y el where recibidos como parámetros.

### 

### Control Grid

Procedimiento para cargar los datos de una tabla recibida como parámetro, filtrando por el where, también recibido

Ver código ejemplo

```vb
Sub CargaHistoricoArticulo ( aNomTabla,aWhere, aCaption )  
' Formulario de mantenimiento
Set lfrm = gcn.AhoraProceso("NewfrmMantenimiento",False,gCn)
lfrm.Form.Width = 10000
lfrm.Form.Height = 7000
lfrm.Form.Caption= aCaption
Set lGrid= lFrm.Grid("HistoricoArticulo")
With lGrid
If Not .Preparada Then
.Agregar = False
.Editar = False
.Eliminar = False
.RowDivider = 6
.ColDivider = 6
.Grid.HeadLines = 1
.CargaObjetos = False
.EditarPorObjeto = False
lsql="Select sc.name Campo , REPLACE (CASE WHEN LEFT (sc.name,2)='D_' THEN RIGHT(sc.name,Len( sc.name)-2) ELSE sc.name END ,'_' ,' ') nombre , " & 
" stB.name tipocampo, st.length long from Sys.syscolumns Sc inner Join sys.systypes St On Sc.xusertype = st.xusertype " & 
" inner Join systypes stB On st.xtype = stb.xtype And st.xtype = stb.xusertype " & 
" WHERE object_id('" & aNomTabla & "') = id " & 
" And Sc.name Not In ('FechaInsertUpdate','IdDoc', 'InsertUpdate')"
Set lr1 = gcn.OpenResultSet (lSQL)
While Not lr1.EOF
lCampo = CStr(lr1("Campo"))
ldescrip = CStr(lr1("nombre"))
lTipo = CStr(lr1("tipocampo"))
lLong = CStr(lr1("long"))
Select Case ltipo
Case "int","smallint" .AgregaColumna "" & lCampo & "" , 800, "" & ldescrip & "", False,,,"#,##0"
Case "varchar","nvarchar" .AgregaColumna "" & lCampo & "" , 3000, "" & ldescrip & "", False
Case "datetime" .AgregaColumna "" & lCampo & "" , 2000, "" & ldescrip & "", False,,,"dd/mm/yyyy hh:mm"
Case "float" ,"decimal" ,"real" ,"money" ,"smallmoney" .AgregaColumna "" & lCampo & "" , 1000, "" & ldescrip & "", False,,,"#,##0.00"
Case "date" ,"smalldatetime" .AgregaColumna "" & lCampo & "" , 1000, "" & ldescrip & "", False,,,"dd/mm/yyyy"
Case Else .AgregaColumna "" & lCampo & "" , 2000, "" & ldescrip & "", False  
End Select
lr1.MoveNext
Wend   
Set lr1=Nothing  
.From = aNomTabla 
.Where = aWhere
.Refresca = True  
End If 
End With   
lFrm.Form.Caption = "Historico de modificaciones del articulo "
lFrm.Carga , True, 4  
Set lFrm = Nothing  
End Sub
```
[](../../../../SCO/ERP%20configuración%20por%20Ctrl+%20F10/Grid/Grid%20-%20Cargar%20grid%20con%20los%20datos%20de%20una%20tabla%20y%20el%20where%20recibidos%20como%20parámetros.md)
