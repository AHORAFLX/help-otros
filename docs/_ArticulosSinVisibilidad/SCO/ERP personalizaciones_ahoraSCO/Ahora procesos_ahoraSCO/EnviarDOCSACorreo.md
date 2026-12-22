# EnviarDOCSACorreo

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Librería</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraListados</p></td><td><p>Listados</p></td><td><p>ENVIARDOCSACORREO</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Public Sub EnviarDocsACorreo(
aObjeto As Object,
Optional aPropietario As Object)
```
Descripción:

Abre un formulario que muestra los documentos del objeto indicado y permite remitirlos por email.

Ejemplo de uso:
    
    

```vb
Set lArticulo = Obj.DameObjeto("Articuloss", "WHERE IdArticulo = 1")
    gCn.AhoraProceso "ENVIARDOCSACORREO", False, lArticulo
```