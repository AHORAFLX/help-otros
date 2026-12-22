# Script - Cerrar el ERP mediante VBScript

### 

### Scripts varios

  

Utilizamos el Object Shell de Windows para matar la aplicación AhoraIni.exe sin mostrar mensajes de advertencia.

  

Ver código ejemplo

  

```vb
Sub Main()  
frmAux.Descargar 'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO.
gcn.Desconecta
Dim oShell
Set oShell = CreateObject ("WScript.Shell")
oShell.Run "taskkill /im AhoraIni.EXE"', , True

End Sub
```

##### Autor: Jose Emilio Sierra Serrano