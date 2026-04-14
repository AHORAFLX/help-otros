# Pestañas - Habilitar y/o seleccionar una pestaña

### 

### Control Tab (Pestañas)

Es posible impedir que una pestaña sea seleccionada, de forma que no se pueda acceder a ella.  
Es útil, por ejemplo, si queremos impedir el uso de cierta funcionalidad, pero queremos que el usuario siga viendo la información.  
También podemos seleccionar una pestaña con el método Selected.

  

Ver código ejemplo

  

`tabs.Item(indicePestaña).Enabled = True  
  
```vb
tabs.Item(indicePestaña).Enabled = False
'Ejemplo: Seleccionar una pestaña y desabilitar otra.
gForm.Controls("TabDatos").item(0).Enabled = false
gForm.Controls("TabDatos").item(1).selected = True`
```
#####   

##### Autor: Pablo Pellicer