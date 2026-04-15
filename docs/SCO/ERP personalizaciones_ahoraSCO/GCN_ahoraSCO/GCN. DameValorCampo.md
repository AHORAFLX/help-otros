# GCN. DameValorCampo

###

### GCN

Public Function DameValorCampo(ByVal SQL As String, Optional ByVal Propiedad As String) As Variant

Sirve para consultar el valor de un campo de un solo registro.
Retorna el valor del campo consultado.

Si la consulta retorna más de un resultado, se pintará el primer registro que encuentre el recordset.
Si no se especifica la propiedad, se retorna el valor correspondiente al primer campo de la consulta.

En caso de pasarle la sql como variable, si la variable es de tipo Variant, dará un error. Deberá hacer la conversión de la variable a String. (ver ejemplo)

Ver código ejemplo

```vb
MsgBox gcn.DameValorCampo ("Select Idempleado, Nombre from empleados_datos where idempleado=0", "Nombre") --Retorna el nombre del empleado 0

MsgBox gcn.DameValorCampo ("Select Idempleado from empleados_datos order by idempleado") --De n empleados, retorna el Id más bajo

--En este ejemplo, se pasa una variable con la cadena SQL. 
--Para que funcione debemos hacer la conversión a string.
lSQL="Select Nombre from empleados_datos where idempleado=" & gcn.IdEmpleado
MsgBox gcn.DameValorCampo (CSTR(lsql))
```
##### Autor: Daniel Ernesto Lutz Llano