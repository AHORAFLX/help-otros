# DamePrecio_Alquiler

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraRutinas</p></td><td><p>Rutinas</p></td><td><p>DamePrecio_Alquiler</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Function DamePrecio_Alquiler(
' Parámetros de entrada:
ByVal aIdArticulo As String, _
ByVal aIdCliente As String, _
ByVal aIdLista As Long, _
ByVal aCantidad As Double, _
ByVal aTipoAlquiler As String, _
' Parámetros de salida:
aPrecio_Euros As Double, _
aSeguro_Euros As Double, _
aDescuento As Double, _
aComision As Double, _
Optional aIdDelegacion As Long = -1)
As Boolean
```
Descripción:

Busca en la base de datos los valores de precio alquiler para el artículo, devolviendo True si los encuentra, en cuyo caso los valores se devuelven en los parámetros de salida.

Ejemplo de uso:
    
    
```vb
aIdArticulo = "AJ1212"
aIdCliente ="3111212"
aIdLista = 1
aCantidad = 1
aTipoAlquiler = 1
gCn.AhoraProceso "DamePrecio_Alquiler", lRet, aIdArticulo, aIdCliente,
aIdLista, aCantidad, aTipoAlquiler, aPrecio_Euros, aSeguro_Euros,
aDescuento, aComision, aIdDelegacion
if (CBool(lRet)) then
msgbox "El precio es " & CStr(aPrecio_Euros)
end if
```