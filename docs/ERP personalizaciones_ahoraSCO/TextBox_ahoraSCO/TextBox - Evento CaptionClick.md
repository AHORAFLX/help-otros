# TextBox - Evento CaptionClick

### 

### Control Text Box

Si la propiedad CaptionLink está activada, este evento permite manejar qué sucede al pulsar F3 con el foco en el combo. Útil para escoger qué formulario queremos que aparezca si el que se lanza automáticamente no cumple la funcionalidad deseada.  
  
Si se pone la variable aCancel al valor True, se cancelará la acción por defecto.  
  
En el caso de que el formato y tipo de dato asignado al control sea FECHA (Ejemplo: TipoDato: "Date", Formato: "Fecha Año Completo - 31/12/1988"), mostrará un calendario al pulsar en la etiqueta.

```vb
Sub Text_CaptionClick(aTexto, aCancel)

 ..If aTexto.name = "nombreTextbox" Then

 ...

 End If  
End Sub
```
#####   

##### Autor: Pablo Pellicer