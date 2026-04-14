# Botonera - Evento BeforeExecute

### 

#### Control Botonera

Se dispara en el momento de pulsar un botón, antes de la acción estándar.  
Útil para cuando queremos detener el código estándar o sustituirlo por procesos personalizados.  
La clave consiste en igualar a true la variable aCancel: "aCancel=true"

  

Ver código ejemplo

  

```vb
Sub Initialize()
gForm.Controls("Botonera").activarScripts = True  
End Sub

```vb
Sub Botonera_BeforeExecute(aBotonera, aBoton, aCancel)
If UCASE(aboton.name) = "NOMBREBOTON" Then
acancel = True
End If  
```vb
End Sub`
```
##### Autor: Pablo Pellicer