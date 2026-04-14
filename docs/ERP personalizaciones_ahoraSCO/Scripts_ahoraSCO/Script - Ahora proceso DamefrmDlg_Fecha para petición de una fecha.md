# Script - Ahora proceso DamefrmDlg_Fecha para petición de una fecha.

###

#### Scripts varios

Configurar formulario de petición de datos para una fecha

Ver código ejemplo

```vb
Sub Main()
       frmAux.Descargar 'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO.
       Set LFRM = GCN.AHORAPROCESO("DamefrmDlg_Fecha", True)
       lfrm.Controls ("LabelMsg").Caption = "Introduzca la fecha de factura"

    lFecha = LFRM.ver
 MsgBox lFecha & " su fecha seleccionada"

End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano