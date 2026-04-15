# Clientes Notas

###   

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraCl</p></td><td><p>Rutinas</p></td><td><p>ClientesNotas</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Public Sub ClientesNotas ( aIdCliente As String, Optional aLocked As Boolean = False, Optional aParent As Object, Optional aModal As Boolean = True)
```
Descripción:

Si el parámetro de la aplicación CLIENTES_VER_NOTAS es ON, busca el cliente y muestra sus notas para permitir modificarlas, añadirles observaciones, etc.

Ejemplo de uso:

  

    
    
```vb
gCn.AhoraProceso "ClientesNotas", False,   gForm.Controls("IdCliente"),   True,   Nothing,   False
```