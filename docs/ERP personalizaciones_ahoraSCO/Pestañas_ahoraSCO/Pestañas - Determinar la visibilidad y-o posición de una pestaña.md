# Pestañas - Determinar la visibilidad y/o posición de una pestaña.

###

### Control Tab (Pestañas)

Determinar la visibilidad la pestaña indicada, de forma que se muestre o no.
Seleccionar una pestaña.
Si es un SSPanel, siempre pone un texto. Para acceder a la propiedad caption es objPestaña.Object.Caption.
Si quiero mover de posición la pestaña, debo de usar la propiedad MOVE del control.

Ver código ejemplo

```vb
'Visiblidad
controlPestañas.item(indicePestañaDeseada).visible = False
controlPestañas.item(indicePestañaDeseada).visible = True

'Para seleccionar una pestaña existente:
controlPestañas.item(indicePestañaDeseada).Selected = True

'Ejemplo de creación de pestaña nueva, ocultar pestañas existentes y seleccionar por defecto la pestaña nueva.

Sub Show
     'Crear el panel
     Set lPnl = gForm.Controls.Add("Threed.SSPanel", "Pers_MiPanel")
     lPnl.Visible=True
     lPnl.Object.Caption = ""
     lPnl.autosize = 3
     'Añado el panel como una pestaña al control Tab.
     gform.controls("TabDatos").InsertItem 100, "Otros", lPnl.Hwnd, 123

     'Oculto las 2 primeras pestañas
     gForm.Controls("TabDatos").item(0).visible=False
     gForm.Controls("TabDatos").item(1).visible=False

     'Selecciono mi pestaña como principal
     gform.controls("TabDatos").Item(100).Selected = true
     'Posicionar la pestaña en segundo lugar
     gform.controls("TabDatos").Item(100).move 1
     gform.controls("TabDatos").Item(1).move 4
end sub
```
##### Autor: Daniel Ernesto Lutz Llano