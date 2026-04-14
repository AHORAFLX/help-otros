# Botonera - Evento AfterExecute

### 

### Control Botonera

Establece las acciones que se lanzarán después de las estándar del botón.  
  
Útil si queremos establecer un comportamiento para un botón creado por nosotros, o si queremos trabajar con los resultados de la funcionalidad estándar (o modificar o añadirlos).

Ver código ejemplo

```vb
Sub Botonera_AfterExecute(aBotonera, aBoton)
If aBoton.name = "NombreBoton" Then 
...
'Aquí el comportamiento
...
End If   
End Sub`
```
##### Autor: Pablo Pellicer