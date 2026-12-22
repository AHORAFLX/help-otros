# Script - Abrir otra conexión y lanzar una stored con otro login.

###

### Scripts varios

Ejecutar un stored procedure con una conexión distinta a la que está logueado el usuario del ERP.
Útil para cuando necesitamos permisos de otro usuario para, por ejemplo, lanzar una stored.

Ver código ejemplo

```vb
' Esta función crea una nueva conexión a la base de datos con el usuario sa y lanza una stored con parámetros.
' Gentileza de nuestro compañero de AXIUM, Ioseba Gárate. ;)

Function Pers_ejecutaStore(nombre)
 Dim conn: Set conn = CreateObject("ADODB.Connection")
 conn.open "Driver={SQL Server};Server=DBSERVER\INSTANCIA;Database=MIDB;Uid=sa;Pwd=*********;"
 Dim cmdUA
 Set cmdUA = CreateObject("ADODB.Command")
 Set cmdUA.ActiveConnection = conn
 cmdUA.CommandText = nombre
 cmdUA.CommandType = 4
 Set Param = cmdUA.CreateParameter("NOMBRE_PARAMETRO", 3, 1, 8, "VALOR_DEL_PARAMETRO" )
 cmdUA.Parameters.Append Param
 Set rs = cmdUA.Execute
 Pers_ejecutaStore= rs.Fields(0).Value
End Function
```
#####

##### Autor: Daniel Ernesto Lutz Llano