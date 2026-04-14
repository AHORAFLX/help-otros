# Ejecutar un procedimiento almacenado (stored procedure)

### 

### Ejecución de storeds

Mediante el siguiente código es posible ejecutar una stored procedure mediante la conexión con la base de datos, así como pasarle los parámetros que ésta pueda necesitar, y recibir, si existe, el valor de retorno del procedimiento.

```vb
Set params = gcn.DameNewCollection
params.Add CLng(param1)
params.Add CLng(param2)
...
params.Add CLng(paramN)
retVal = gcn.EjecutaStoreCol("nombreStoredProcedure", params)
```
#####   

##### Autor: Pablo Pellicer