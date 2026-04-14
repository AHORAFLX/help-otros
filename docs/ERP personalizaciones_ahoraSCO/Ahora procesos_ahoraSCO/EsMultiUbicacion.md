# EsMultiUbicacion

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraMov</p></td><td><p>StockUtils</p></td><td><p>EsMultiUbicacion</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Function EsMultiubicacion(
aIdArticulo As String) As Boolean
EsMultiubicacion = CBool(VGetNumber(gCn.DameValorCampo("SELECT " &_
"MultiUbicacion FROM DefinicionProd Def INNER JOIN Articulos Art "&_
" ON Art.IdDefProd=Def.IdDefProd WHERE Art.IdArticulo=" &_
SqlString(aIdArticulo))) <> 0)
End Function
```
Descripción:

Indica si un artículo es multiubicación.

Ejemplo de uso:
    
    
```vb
lMov = gCn.AhoraProceso("EsMultiubicacion", False,
gForm.grdLineas.GetValue("IdArticulo"))
```