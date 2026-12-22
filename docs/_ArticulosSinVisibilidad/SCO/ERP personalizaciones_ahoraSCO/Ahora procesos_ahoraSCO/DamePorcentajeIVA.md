# DamePorcentajeIVA

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraRutinas</p></td><td><p>Rutinas</p></td><td><p>DamePorcentajeIVA</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Public Function DamePorcentajeIVA (aIdIva As Integer) As Double
```
Descripción:

Devuelve el valor porcentaje de Iva para el tipo de Iva especificado como parámetro aIdIva, Se almacenan en la tabla "Ivas" de la base de datos, cuyo contenido es similar al mostrado:

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>IdIVA</p></td><td><p>Descrip</p></td><td><p>Porcentaje</p></td></tr><tr><td><p>0</p></td><td><p>IVA 21% - GENERAL</p></td><td><p>21</p></td></tr><tr><td><p>1</p></td><td><p>IVA 10% - REDUCIDO</p></td><td><p>10</p></td></tr><tr><td><p>2</p></td><td><p>IVA 4% - SUPER REDUCIDO</p></td><td><p>4</p></td></tr><tr><td><p>3</p></td><td><p>EXENTO DE IVA</p></td><td><p>0</p></td></tr><tr><td><p>5</p></td><td><p>IVA ADUANA</p></td><td><p>21</p></td></tr><tr><td><p>6</p></td><td><p>IVA RECUPERACIÓN</p></td><td><p>0</p></td></tr><tr><td><p>7</p></td><td><p>IVA 12% - AGRARIO</p></td><td><p>12</p></td></tr></tbody></table>

 

Ejemplo de uso:
    
    

```vb
Dim lTotal    As Double
    Dim lLinea    As Double
    Dim lRs       As IRecordset
    Dim lRet      As Variant
    Set lRs = gCn.OpenResultset("SELECT * FROM Seguimiento WHERE IdParte=1")
    Do While Not lRs.EOF
    lLinea = lRs!CosteCantEuros.Value * !Cantidad.Value
    lLinea = lLinea - ((lLinea * lRs!Descuento.Value) / 100)
    lLinea = lLinea + (lLinea * gCn.AhoraProceso("DamePorcentajeIVA",
    lRet, lRs!Iva.Value) / 100)
    lTotal = lTotal + lLinea
    lRs.MoveNext
    Loop
```