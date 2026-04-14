# Botonera - Evento HabilitaBotones

### 

### Control Botonera

Rellenar el comportamiento de este evento permite establecer acciones que se lanzarán en el momento de inicialización de la botonera.  
  
Útil para crear o habilitar botones bajo ciertas condiciones.

Ver código ejemplo

```vb
Sub Botonera_HabilitaBotones(aBotonera)
On Error Resume Next
Set lBoton = Nothing
Set lBoton = abotonera.boton("GFACTURA")
If lBoton Is Nothing Then
abotonera.botonadd " Generar Factura ", "GFACTURA",,,,123
End If  
End Sub`
```
##### Autor: Pablo Pellicer