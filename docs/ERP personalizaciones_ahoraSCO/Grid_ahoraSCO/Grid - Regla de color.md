# Grid - Regla de color

###

### Control Grid

Cuando vamos a configurar un grid y quiero pintar una celda en concreto o una columna entera, o una línea y que el pintarla o no, o el color vaya en función a un valor en concreto, debo aplicar una regla de color.
Para definir una regla de color, debo añadir a la grid de configuración la columna que voy a pintar. Además debo tener marcado el check de "Regla color" y a continuación pulsar el botón de regla de color. Éste me abre un código de ejemplo que tendré que manipular para obtener el resultado deseado.
La función (f) que debo programar, recibe los siguientes parámetros:
x as Variant -- Valor de la celda
aBackColor as Long -- BackColor a devolver
aForeColor as Long -- ForeColor a devolver
aBookMark as Variant -- Bookmark de la linea
aGrid as TDBGrid -- El grid

gCn as AhoraSistema.Conexion


`Si quiero pintar una celda de la columna en función al valor que tiene la celda, en este caso es X`

##### Autor: Daniel Ernesto Lutz Llano

```vb
'Modificar ejemplo. Borrar datos sobrantes
Sub f(x,aBackColor,aForeColor,aBookMark, aGrid)
'------------------------------------------------------------
' x as Variant -- Valor de la celda
' aBackColor as Long -- BackColor a devolver
' aForeColor as Long -- ForeColor a devolver
' aBookMark as Variant -- Bookmark de la linea
' aGrid as TDBGrid -- El grid
'------------------------------------------------------------
' gCn as AhoraSistema.Conexion
'------------------------------------------------------------
If CInt(X)>10 Then
aBackColor = vbred
aForeColor = vbYellow
End If

End Sub

Si la columna que quiero pintar depende de valores que están en otra celda, puedo hacer referencia al valor de la misma de ésta manera:
aGrid.Array.Value(CLng(aBookMark), CLng(aGrid.Columns("ColumnaAEvaluar").ColIndex))

'Modificar ejemplo. Borrar datos sobrantes
Sub f(x,aBackColor,aForeColor,aBookMark, aGrid)
'------------------------------------------------------------
' x as Variant -- Valor de la celda
' aBackColor as Long -- BackColor a devolver
' aForeColor as Long -- ForeColor a devolver
' aBookMark as Variant -- Bookmark de la linea
' aGrid as TDBGrid -- El grid
'------------------------------------------------------------
' gCn as AhoraSistema.Conexion
'------------------------------------------------------------
' Si la columna a pintar no es la columna a consultar..
' Pinto esta celda si el precio (dato en otra celda) es mayor que 100
lPrecio = aGrid.Array.Value(CLng(aBookMark), CLng(aGrid.Columns("Precio").ColIndex))

If CDbl(lPrecio)>100 Then
aBackColor = vbWhite
aForeColor = vbRed
Else
aBackColor = vbWhite
aForeColor = vbBlack    End If
End Sub
```
[](Grid%20-%20Regla%20de%20color.md "Teclas de acceso rápido")