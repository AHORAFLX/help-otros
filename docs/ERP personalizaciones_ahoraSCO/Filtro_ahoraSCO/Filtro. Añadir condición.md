# Filtro. Añadir condición

### Control Filtro

Añade una condición al control filtro (cntFiltroUsuario).
ControlFiltro.AgregaCondicion aCampo, aCond, aValor, [aConector]

aCampo: Nombre del campo del grid al que está conectado.
aCond *: "LIKE", ">", ">=" "<", "<=", "=", "Is Null"
(*) nota: en algunas versiones antiguas, la condición debe ir con un espacio al final.
aValor: Variant. En caso de ser una fecha, debe ir en formato dd/mm/yyyy
aConector: "And", "Or"

Ver código ejemplo

```vb
' Esta rutina añade dos condiciones a un filtro
Sub filtrar
     Dim lfil 'As AhoraOCX.cntFiltroUsuario
     Set lfil = gForm.Controls("filMtmto")(0)
     'Me.AgregaCondicion aCampo, aCond, aValor, [aConector]
     lfil.limpiafiltro
     lfil.AgregaCondicion "Descrip","LIKE ","%Ingl%","AND"
     lfil.AgregaCondicion "IdIdioma",">= ","1","AND"
     lfil.Filtra
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano