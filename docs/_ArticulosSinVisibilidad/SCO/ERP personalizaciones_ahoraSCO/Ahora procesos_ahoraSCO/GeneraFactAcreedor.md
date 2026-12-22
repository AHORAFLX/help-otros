# GeneraFactAcreedor

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Librería</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraConta</p></td><td><p>Conta</p></td><td><p>GeneraFactAcreedor</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Function GeneraFactAcreedor(
aObjeto As Object,
aSerie As Long,
aFechaFact As Date,
Optional aNumFactProv As String = "") As Object
```
Descripción:

Genera y devuelve un objeto factura de acreedor.

Ejemplo de uso:
    
    
```vb
' Generar Factura Rectificativa
Set lFrm = New frmDatosFactRect
    lFrm.Carga eTipoSerie_Proveedor
    If lFrm.OK Then
    lSerie = lFrm.Serie
    lMotivo = lFrm.MotivoRect
    lFecha = lFrm.Fecha
    lNumFactProv = lFrm.NumFactProv
    Set lObj = gForm.EObjeto.Obj ' la factura origen
    Set lFactAcreedor = gCn.AhoraProceso("GeneraFactAcreedor", False,
    lObj, lSerie, lFecha, lNumFactProv)
    If lFactAcreedor Is Nothing Then
    Msgbox "Error creando la factura Rectificativa"
    else
    Msgbox "Se ha creado la factura Rectificativa "  &
    lFactAcreedor.Propiedades("IdFactura")
    End If
    End If
```