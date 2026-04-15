# Menú - Cambiar o acceder a propiedades de un ítem

### 

### Control Menú

Con este código es posible acceder a las propiedades de un ítem de menú, para consultarlas o modificarlas.  
  
Por ejemplo, podemos ocultar (Visible) o deshabilitar (Enabled) un ítem.


```vb
'Alternativa 1  
gForm.Controls("nombreMenu").ColTools(indiceItem).PROPIEDAD
'Alternativa 2
gForm.Controls("nombreMenu").Tools("NombreItem").PROPIEDAD
'Ejemplo
Sub show ()
gForm.Controls("mnuMain").Tools("mnu_Ver").visible=False  
end sub
```

##### Autor: Pablo Pellicer