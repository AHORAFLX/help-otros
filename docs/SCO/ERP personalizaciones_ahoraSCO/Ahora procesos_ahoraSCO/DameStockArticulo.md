# DameStockArticulo

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraMov</p></td><td><p>StockUtils</p></td><td><p>DameStockArticulo</p></td></tr></tbody></table>

 

Implementación:
    
    
```vb
Public Function DameStockArticulo(
ByVal aIdArticulo As String,
Optional aIdAlmacen As String,
Optional ByVal aIdUbicacion As String,
Optional aLote As String,
Optional aIdEmbalaje As String,
Optional aPrp As DatosMovAlmItmPrp,
Optional aCampoStock As Long = eCampoStockReal,
Optional aStockUnidad As Long = eStockPrincipal,
Optional aNSerie As String)
As Double
```
Descripción:

Devuelve el stock de un artículo.

Ejemplo de uso:
    
    
```vb
aValor = gCn.AhoraProceso("DameStockArticulo", False,
gForm.grdLineas.GetValue("IdArticulo"),
gForm.grdLineas.GetValue("IdAlmacen"),
gForm.grdLineas.GetValue("IdUbicacion"),
gForm.grdLineas.GetValue("Lote"),
gForm.grdLineas.GetValue("IdEmbalaje")
```