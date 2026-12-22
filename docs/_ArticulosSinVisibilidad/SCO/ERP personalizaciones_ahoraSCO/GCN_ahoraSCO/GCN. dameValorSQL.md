# GCN. dameValorSQL

###

### GCN

Función que sirve para recoger más de un campo de una sentencia SQL.
La función gcn.dameValorCampo sólo permite recoger un solo valor de la sentencia, con éste método podemos traernos más de uno.
- Parámetros de entrada: Sentencia SQL (string), si se muestran mensajes de error (booleano), array o lista de columnas de la consulta con su respectivas variables separadas por coma.

Ver código ejemplo

- Ejemplo para ejecutar en script de panel de favoritos.
- Metemos en las variables lIdEmpleado, lNombre y lApellidos, el Id, nombre y apellido de un empleado

```vb
Sub Main()
frmAux.Descargar

gcn.damevalorsql "Select top 1 IdEmpleado, Nombre,Apellidos from Empleados_Datos",True,"IdEmpleado",lIdEmpleado,"Nombre",lNombre,"Apellidos",lApellidos
MsgBox "IdEmpleado: " & lIdEmpleado & " " & "Nombre: " & lNombre & " " & lApellidos

End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano