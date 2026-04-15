# Control gCn (conexión) - Todo lo que debes saber.

###   

Es una de las clases administradoras del ERP, por lo cual es instanciada una sola vez. A través de éste objeto tendremos acceso a las funciones más importantes.

  

A través de éste objeto accederemos también a las propiedades de la conexión tales como Delegación, Usuario, etc.

  

A continuación se muestra un resumen de las principales propiedades y métodos

_FUNCIONES DE CONSULTA_

DameValorCampo:

  

Descripción: Obtiene el valor de un campo de tabla/vista de bbdd.

  

Parámetros de entrada: Instrucción SQL (con el nombre de campo como única columna de resultados)

  

Parámetros de salida: Variant

  

Ejemplo:

  

    
    
```vb
Variable = gcn.DameValorcampo("Select RazonSocial From Clientes_Datos Where IdCliente = '00000’")
Sub Show()  
Dim lPathDocumentos    
lPathDocumentos  = gcn.DameValorCampo("SELECT Valor FROM Ceesi_configuracion  WHERE parametro = 'PATHFICHEROS'")   
MsgBox lPathDocumentos 
End Sub
```

DameValorSql:

  

Descripción: Ejecuta una consulta SQL devolviendo un único registro con las columnas especificadas de la clausula SELECT.

  

Parámetros de entrada: Sentencia SQL (string), si se muestran mensajes de error (booleano), array o lista de columnas de la consulta con su respectivas variables separadas por coma.

  

Parámetros de salida: Variables definidas previamente en la llamada a DameValorSQL (Variant)

  

Ejemplo:

  

    
    
```vb
Sub Main()  
gcn.damevalorsql "Select top 1 IdEmpleado, Nombre,Apellidos  
from Empleados_Datos",True,"IdEmpleado",lIdEmpleado,"Nombre",lNombre,"Apellidos",lApellidos  
MsgBox "IdEmpleado: " & lIdEmpleado & " " & "Nombre: " & lApellidos  frmAux.Descargar 
End Sub
```


EsAdmonUser:

  

Descripción: Devuelve un Booleano indicando si el usuario actual pertenece al grupo GRUPOADMIN.

  

Parámetros de salida: Boolean

  

Ejemplo:

  

    
    
```vb
Variable = gcn.EsAdmonUser
```
IdEmpresa:

  

Descripción: Obtiene la empresa donde está actualmente logueado el usuario.

  

Parámetros de salida: Long

  

Ejemplo:

  

    
    
```vb
Variable = gcn.Idempresa
```
IdDelegacion:

  

Descripción: Obtiene la delegación donde se ha logueado el usuario

  

Parámetros de salida: Long

  

Ejemplo:

  

    
    
```vb
Variable = gcn.IdDelegacion
```
IdDepartamento:

  

Descripción: Obtiene el departamento donde se ha logueado el usuario.

  

Parámetros de salida: Long

  

Ejemplo:

  

    
    
```vb
Variable = gcn.IdDepartamento
```
IdEmpleado:

  

Descripción: Obtiene el Id Empleado del usuario

  

Parámetros de salida: Long

  

Ejemplo:

  

    
    
```vb
Variable = gcn.IdEmpleado
```
BDAActual:

  

Descripción: Devuelve la base de datos actual

  

Parámetros de salida: String

  

Ejemplo:

  

    
    
```vb
Variable = Gcn.BDAActual
```
UsuarioActual:

  

Descripción: Devuelve el usuario que hizo login

  

Parámetros de salida: String

  

Ejemplo:

  

    
    
```vb
Variable = Gcn.UsuarioActual
```
BuscarPropiedad:

  

Descripción: Devuelve el valor de un campo especificado data una consulta SQL

  

Parámetros de entrada: Propiedad (String) , instrucción SQL (String)

  

Parámetros de salida: Variant

  

Ejemplo:

  

    
    
```vb
Variable = gCn.BuscarPropiedad("Maximo", "Select IsNull(Max(IdLista),0)+1 Maximo From Listas_PRecios_Cli")
```
Existe:

  

Descripción: Consulta si un campo existe en la tabla

  

Parámetros de entrada: Campo (String), valor a comprobar (Variant), tabla donde se quiere buscar (String) e instrucción WHERE (String, opcional). Si se le pasan datos en el parámetro Where, ingora los anteriores.

  

Parámetros de salida: Verdadero / Falso. Devuelve True si existe ese campo en la base de datos.

  

Ejemplo:

  

    
    
```vb
If gCn.Existe("IdArticulo", "arti001", "Articulos") Then     
MsgBox ("Ya existe el artículo")  
End IF
```
ExisteSqlObj:

  

Descripción: Consulta un objeto de SQL (tabla, campo, procedimiento, desencadenador, etc.).

  

Parámetros de entrada: Nombre del objeto (String)

  

Parámetros de salida: Verdadero / Falso

  

Ejemplo:

  

    
    
```vb
If gCn.ExisteSqlObj("clientes_datos") = True Then   
MsgBox "Existe" Else   
MsgBox "No existe" 
End If
```

_FUNCIONES DE EJECUCIÓN_

EjecutaStore:

  

Descripción: Ejecuta un procedimiento almacenado en la BBDD, enviando los parámetros en una matriz.

  

Parámetros de entrada: Nombre del procedimiento almacenado (String) y lista de parámetros en una matriz (Variant)

  

Parámetros de salida: Verdadero/Falso. devuelve True si se ha ejecutado correctamente.

  

Ejemplo:


```vb
lMatlParam(0) = lwhere lMatlParam(1) = lusuario lMatlParam(2) = lorden  
If Not gCn.EjecutaStore("NombreProceso ", lMatlParam) = True Then   
MsgBox "Error"   
Exit Sub 
Else   
MsgBox "Proceso ejecutado correctamente", vbInformation 
End If
```
  

  

EjecutaStoreCol:

  

Descripción: Ejecuta un procedimiento almacenado en la BBDD, devolviendo los parámetros en una colección.

  

Parámetros de entrada: Nombre del procedimiento almacenado (String) y una colección con los parámetros (Variant).

  

Parámetros de salida: Verdadero/Falso, devuelve True si se ha ejecutado correctamente.

  

Ejemplo:

  

    
    

```vb
Set lCol = gcn.DameNewCollection lCol.add lwhere lCol.add lusuario lCol.add lorden If Not gCn.EjecutaStoreCol("NombreProceso ", lCol) = True Then   MsgBox "Error"    Exit Sub Else   MsgBox "Proceso ejecutado correctamente", vbInformation End If

     Set lColParam = gcn.dameNewCollection   lColParam.Add "20090101" lColParam.Add "20091231" lColParam.Add "Texto1"  lColParam.Add 0  'Preparo la llamada a la stored If gcn.EjecutaStoreCol ("pCliente_Store", lColParam) Then    'Recupero el Valor del parámetro de salida   MsgBox "Valor parámetro salida: " & lColParam.item(4) ,vbinformation Else   'Comprobar que exista la store.   MsgBox "Error al ejecutar el procedimiento. " End If --- EN BBDD--- CREATE PROCEDURE [dbo].[pCliente_Store] @Parametro1 varchar(30), @Parametro2 varchar(30), @Parametro3 varchar(50), @Parametro4 varchar(50) OUTPUT  AS BEGIN --Procedimiento que me devuelve la diferencia en días entre las fechas pasadas.  SELECT @Parametro4=DATEDIFF(day,@Parametro1, @Parametro2)   --Incorrecto --RETURN 0 --Correcto RETURN -1 END ---Asignar permisos mediante zAsignapermisos

    Sub ejEjecutaStorecol  Dim lParam   Set lParam = gcn.DameNewCollection  lParam.add "0"  lParam.add CStr(gForm.Controls("IdCliente").text)  If Not gCn.EjecutaStorecol("PClientes_Datos_CopiarArt", lParam) Then    MsgBox "No se han podido copiar los datos."  Else    MsgBox  "Datos copiados."    gForm.Controls("EObjeto").refresh  End If End Sub
```

EjecutaStoreResult:


Descripción: Ejecuta un procedimiento almacenado en la BBDD, enviando los parámetros en una matriz.

  

Parámetros de entrada: Nombre del procedimiento almacenado (String) y una lista de parámetros en una matriz (Variant, opcional)

  

Parámetros de salida: Devuelve un RecordSet de tipo IRecordSet.

  

Ejemplo:

  

    
    
```vb
Variable = Gcn.EjecutaStoreResult ("NombreProceso", lMatlParam)
```
ExecuteSQL:

  

Descripción: Ejecuta una instrucción SQL en la base de datos.

  

Parámetros de entrada: Instrucción SQL(String), descripción de Error de salida(String, opcional), número de error (Long, opcional), número de registros afectados (Variant, opcional), si se muestra sólo el último error (Boolean, opcional, por defecto 

  

True), tipo de ejecución (Enumeración de tipo eExecTipo, por defecto 0)

```vb
Public Enum eExecTipo   
eExecAsyncExecute = 16   
eExecAsyncFetch = 32   
eExecAsyncFetchNonBlocking = 64   
eExecExecuteNoRecords = 128   
eExecExecuteStream = 1024 
End Enum
```
  

Parámetros de salida: Devuelve True si se ha ejecutado correctamente.

  

Ejemplo:

  

    
    
```vb
Gcn.ExecuteSql "INSERT INTO Conta_Subcuentas(IdEjercicio,Subcuenta,Descrip) VALUES (1,’70000000’,’Ventas’)"
Dim lError 
If Not gCn.ExecuteSql "INSERT INTO Conta_Subcuentas(IdEjercicio, Subcuenta, Descrip) VALUES (1,’70000000’,’Ventas’)" Then  
MsgBox "Error insertando subcuenta" 
Else  
MsgBox "Subcuenta insertada sin errores" 
End If
```

OpenResultSet:

  

Descripción: Obtiene un conjunto de registros de BBDD

  

Parámetros de entrada: Consulta a ejecutar (String), tipo de cursor (Enumeración, opcional, por defecto eCurDinamico), tipo de bloqueo(Enumeración, opcional, por defecto eBloqSoloLectura), opciones (Long, opcional, por defecto -1), si traza los pasos (Boolean, opcional, por defecto True)

```vb
Enum 
eCursorTipo   
eCurDinamico = CursorTypeEnum.adOpenDynamic   
eCurRecorrer = CursorTypeEnum.adOpenForwardOnly   
eCurConjuntoClaves = CursorTypeEnum.adOpenKeyset   
eCurEstatico = CursorTypeEnum.adOpenStatic   
eCurSinDefinir = CursorTypeEnum.adOpenUnspecified 
End Enum 


Enum 
eBloqueoTipo   
eBloqOptimistaLotes = LockTypeEnum.adLockBatchOptimistic   
eBloqOptimista = LockTypeEnum.adLockOptimistic   
eBloqPesimista = LockTypeEnum.adLockPessimistic   
eBloqSoloLectura = LockTypeEnum.adLockReadOnly   
eBloqSinDefinir = LockTypeEnum.adLockUnspecified 
End Enum
```
  

Parámetros de salida: un RecordSet de tipo IRecordSet

  

Ejemplo:

  

    
    

```vb
Set lcursor = gCn.OpenResultSet("SELECT descrip FROM vArticulos_Vehiculos") 
Do While Not lCursor.Eof  lVehi = lCursor.Campos("descrip ").Value  Msgbox lVehi lCursor.MoveNext Loop
sql= "Select * from VDocumentos where tabla like 'cliente'  and iddocobjeto = "&gForm.Controls("EObjeto").ObjGlobal.Propiedades("IdDoc") Set lrs = gCn.OpenResultSet (sql,2,3) If lrs.EOF  Then    
MsgBox "No hay documentos vinculados a este cliente",vbinformation   
Exit Sub 
Else    
MsgBox "Hay documentos vinculados a este cliente"  ,vbinformation   
Exit Sub 
End If
```

AhoraProceso:
Descripción: Ejecuta un proceso Ahora_Proceso.

  

Parámetros de entrada: Nombre del proceso (String), parámetro de retorno (Variant), array con los parámetros que pide el proceso.

  

Parámetros de salida: Valor que retorna el proceso

  

Ejemplo:

```vb
Sub Main()  ç
lE_Mail = "destinatario@dominio.es"  
lAsunto = "Prueba de Asunto"  
lDetalle = "Prueba de Detalle"  
'lArchivo = "TPV.txt"  
lRutaArchivo = "F:\Temp\datos.txt"  
gCn.AhoraProceso "Enviar_Correo", False, gCn, False, 
lE_Mail, lAsunto, 
lDetalle, "nada", 
lRutaArchivo  frmAux.Descargar      
'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO. 
End Sub
```
ActualizaValorCampo:

  

Descripción: Actualiza el valor de un campo dado en los registros especificados en la consulta SLQ.

  

Parámetros de entrada: Instrucción SLQ (String), la propiedad a modificar (String), el valor nuevo (Variant)

  

Parámetros de salida: Verdadero / Falso. Devuelve verdadero si se ha actualizado correctamente.

  

Ejemplo:

  

    
    
```vb
gcn.ActualizaValorCampo("Select * From Articulos", "descrip", "descripción nueva")
gcn.ActualizaValorCampo("Select * From Articulos where IdArticulo = "1"", "descrip", "descripción nueva")
lsql= "Select * From clientes_datos where IdCliente = " & gForm.Controls("EObjeto").ObjGlobal.Propiedades("IdCliente") If Not gcn.ActualizaValorCampo (lsql, "direccion", "dirección nueva") 
Then   
MsgBox "No se han podido actualizar los datos." 
Else   
gForm.Controls("EObjeto").refresh   MsgBox  "Datos actualizados." 
End If
```
BeginTrans, CommitTrans, RollbackTrans:

  

Descripción: Inicia, confirma o deshace la transacción.

  

Parámetros de salida: Verdadero / Falso. Devuelve verdadero si se ha ejecutado correctamente.

  

Ejemplo:

  

    
    
```vb
gCn.BeginTrans 'acciones con control de errores 
If todoOk = True   
gCn.CommitTrans   
MsgBox "Finalizado correctamente" 
Else   
gCn.RollbackTrans   MsgBox "Error" 
End If
Sub ejTransacciones  
gCn.BeginTrans  
lsql= "Select * From clientes_datos where IdCliente = " 
'& gForm.Controls("EObjeto").ObjGlobal.Propiedades("IdCliente")  
If Not gcn.ActualizaValorCampo (lsql, "direccion", "dirección nueva") Then   
MsgBox "No se han podido actualizar los datos."     
gCn.RollbackTrans  
Else    
gForm.Controls("EObjeto").refresh    
MsgBox  "Datos actualizados."    
gCn.CommitTrans  
End If 
End Sub
```