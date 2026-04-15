# Dame Asistente

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraAsistentes</p></td><td><p>Asistentes</p></td><td><p>DameAsistente</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Function DameAsistente(aCn As Conexion) As Object
```
Descripción:

Abre el formulario genérico asistente. Permite seleccionar de forma amigable, permitiendo filtros y búsquedas y configurables. Para utilizarlo se emplea el Ahora Proceso para generar el formulario, después se le añaden los filtros y finalmente se emplea la función pública carga del formulario para recuperar el ítem seleccionado.
    
    
```vb
Public Function Carga(\naSource As String,\naWhere As String,\naOrder As String,\nOptional aDataField As String, _\nOptional aValue As Variant,\nOptional aWidth As Single,\nOptional aHeight As Single, _\nOptional aPropietario As Object, _\nOptional ByVal aLoad As Boolean = False, _\nOptional aControlFoco As eAsistenteFoco = eFiltrarPor)   As Variant
```
Ejemplo de uso:
    
    

```vb
Set lAsist = gCn.ahoraProceso("DameAsistente", False, gCn)
    lAsist.Caption = "Seleccione el contacto:"
    lAsist.AddField "IdContacto","IdContacto","numeric",1000,,,True
    lAsist.AddField "Nombre", "Nombre", "String", , True, , False
    lAsist.AddField "E_Mail", "e-mail", "String", 1000, , False
    lValue = lAsist.Carga("Contactos", "", "Nombre", "IdContacto",
    lValue, , , gForm)
```