# Script - Abrir explorador WEB

###

### Scripts varios

Abrir el explorador web, ya sea Chrome, internet explorer o el que tengamos por defecto.
Usaremos el shell de windows para este caso.

Ver código ejemplo

```vb
Sub Main()
 frmAux.Descargar 'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO.
 'ChromeUrl
 'ExplorerUrl
 DefaultExplorer
End Sub

Sub ChromeUrl ()
 Dim iURL
 Dim objShell

 iURL = "www.google.es"

 Set objShell = CreateObject("Shell.Application")
 objShell.ShellExecute "chrome.exe", iURL, "", "", 1
End Sub

Sub ExplorerUrl ()
 Dim iURL
 Dim objShell

 iURL = "www.google.es"

 Set objShell = CreateObject("Shell.Application")
 objShell.ShellExecute "IExplore.exe", iURL, "", "", 1
End Sub

 Sub DefaultExplorer
 Set objShell = CreateObject("WScript.Shell")
 iURL = "www.google.es"
 objShell.run(iURL)
End Sub
```
##### Autor: Daniel Ernesto Lutz Llano

[](Script%20-%20Abrir%20explorador%20WEB.md "Teclas de acceso rápido")