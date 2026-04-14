# Script - Asistente de selección de artículos F2.

###

### Scripts varios

Utilizar el asistente de artículos para complementar procesos personalizados.
NOTA: En versiones inferiores a la 4.1.700. El formulario propietario debe tener cargado un objeto en un control de tipo EnlaceObjetos, llamado EObjeto. Ya que el asistente utiliza esa información extrayéndola de Propietario.EObjeto.ObjGlobal. Busca el tipo de objeto (Articulo, Pedido, etc) y en sus propiedades busca el IdDoc.
Solo puede ser llamado desde un formulario de objeto.
A PARTIR DE LA VERSIÓN 4.1.700 PUEDE SER UTILIZADO DESDE CUALQUIER CONTEXTO.

[](http://videos.ahora.es/ScriptSamples#111)

[](http://videos.ahora.es/ScriptSamples#111)

Ver código ejemplo

```vb
'Este asistente añade líneas de oferta, de acuerdo a la selección de artículos realizada en un grid.
'Llamar al formulario asistente F2 para selección de artículos y cantidades. Llamada al AHORAPROCESO: AsistenteArticulos
'El ejemplo está programado en el formulario de artículo

Sub Initialize()
 gform.Botonera.BotonAdd "Asistente", "pers_botAsistente", , 0, True, 123
 gform.Botonera.activarscripts=True
End Sub

 Sub Botonera_AfterExecute(aBotonera, aBoton)
 Select Case aboton.name
 Case "pers_botAsistente"
 AsistentePersonalizado
 End Select
 End Sub

Sub AsistentePersonalizado()
 Dim lIdarticulo ' El valor actual del campo
 Dim lPropietario ' El formulario desde donde se abre el asistente
 Dim lArray ' El xArraydb con los Articulos y Cantidades.
 Dim i 'As Integer
 lIdarticulo = "0"
 Set lPropietario = gForm
 Set lArray = gCn.AhoraProceso("AsistenteArticulos",False, CStr(lIdarticulo), lPropietario , "") ' El último parámetro es una sql de selección de artículos
            If Not lArray Is Nothing Then
 If lArray.UpperBound(1) >= lArray.LowerBound(1) Then
 For i = lArray.LowerBound(1) To lArray.UpperBound(1)
 'obtener los resultados de selección:
 MsgBox "IdArticulo: " & lArray(i, 0) & ", Cantidad: " & lArray(i, 1)
 Next
 End If
 End If
End Sub
```
##### Autor: Daniel Ernesto Lutz Llano

[](Script%20-%20Asistente%20de%20selección%20de%20artículos%20F2.md "Teclas de acceso rápido")