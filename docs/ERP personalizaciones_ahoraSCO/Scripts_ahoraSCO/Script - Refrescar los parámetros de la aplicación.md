# Script - Refrescar los parámetros de la aplicación

###

### Scripts varios

Si se cambian los parámetros desde código VBScript, es necesario refrescar los parámetros, bien saliendo de la aplicación o ejecutando la instrucción:
gcn.Sesion.refrescarParametros


```vb
Sub Main()
 frmAux.Descargar 'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO.
 gcn.executesql "exec ZConfiguracionUpdate 'PATH_TEMPORAL_COPIAS','\\server\SKLBAK\'"
 gcn.Sesion.refrescarParametros
 MsgBox "El Parámetro PATH_TEMPORAL_COPIAS ha sido cambiado"
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano