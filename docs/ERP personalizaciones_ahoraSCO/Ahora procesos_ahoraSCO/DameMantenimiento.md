# DameMantenimiento

####   

<table border="1" cellpadding="2" cellspacing="2"><tbody><tr><td><p>Libreria</p></td><td><p>Clase</p></td><td><p>Metodo</p></td></tr><tr><td><p>AhoraAsistentes</p></td><td><p>Asistentes</p></td><td><p>DameMantenimiento</p></td></tr></tbody></table>

 

  

Implementación:
    
    
```vb
Sub DameMantenimiento(
aCn As Conexion,
aMantenimiento As String,
Optional aTitulo As String = "",
Optional aModal As Boolean = True,
Optional aIcono As Long = eicoahora)
```
Descripción:

Abre el formulario de mantenimientos de las tablas de configuración del sistema.

Ejemplo de uso:

  

  

  

```vb
gCn.AhoraProceso "DameMantenimiento", False, gCn, "Terminales_Tipos", "Tipos de Terminales", False
```