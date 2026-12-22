# Imprimir Fichero / Imprimir Fichero Ver / Imprimir Listado Varios

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraListados</p></td><td><p>Listados</p></td><td><p>ImprimirFichero</p></td></tr><tr><td><p>AhoraListados</p></td><td><p>Listados</p></td><td><p>ImprimirFicheroVer </p></td></tr><tr><td><p>AhoraListados</p></td><td><p>Listados</p></td><td><p>ImprimirListadoVarios</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Public Sub ImprimirFichero / ImprimirFicheroVer(
aCn As Conexion,
aObjeto As Object,
aFichero As String,
Optional aDescripcion As String,
Optional aWhere As String,
Optional aVer As Byte = 0,
' 0 FormShow: mostrar ventana selección report
' 1 Preview : visualizacion Directa
' 2 Print: Imprimir directo
Optional aParentForm As Object = Nothing)
Public Sub ImprimirListadoVarios(
aCn As Conexion,
aListado As String,
Optional aWhere As String,
Optional aVer As Byte = 0,
Optional aParentForm As Object = Nothing)
```
Descripción:

Permite imprimir informes RPT ya creados, pueden ser los predeterminados de cierto objeto o informes sin objeto, con o sin filtros.

Ejemplo de uso:
    
    

```vb
Dim lListado  As String
    Dim lSQL      As String
    lListado = "PedidoRealquiler.rpt"
    lSQL = "Where Contratos_Realquiler_Cab.IdPedido='" &
    SqlString(pIdPedido, False) & "'"
    gCn.AhoraProceso "ImprimirFichero", False,
    gCn, Nothing, lListado, "", lSQL, pPreview
    Dim lObj As Colecciones
    Dim lSql As String
    lSql = "IdFactura = 2154 AND IdEfecto = 2144"
    Set lObj = gCn.Obj.DameColeccion("EfectosProv", lSql, , False)
    gCn.AhoraProceso "ImprimirFichero", False, gCn, lObj, ""
    Sub Botonera_AfterExecute(aBotonera, aBoton)
    If aBoton.Name = "botImprimir" Then
    gCn.AhoraProceso "ImprimirFichero", False,
    gCn,
    Nothing,
    "RUTA\NombreDelListado.rpt",
    "",
    "WHERE RecogidaMaterial.IdCliente = 23"
    End If
    End Sub
```