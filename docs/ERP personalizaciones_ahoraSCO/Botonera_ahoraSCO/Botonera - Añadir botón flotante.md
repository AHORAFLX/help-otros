# Botonera - Añadir botón flotante

###

### Control Botonera

Añade un botón flotante en un formulario.
Como no tenemos acceso a controlar los eventos de un cmdButton (por ejemplo) podemos crearnos una botonera con un único botón para posicionarlo dentro del formulario como si fuera un botón flotante.

Código ejemplo

```vb
Sub Show()
 'Añadir boton al formulario de pedidos en la pestaña ppal
 Set lObj = gForm.Controls.Add("AhoraOCX.cntBotonera", "botPers_Cobro",gForm.Controls("FraDatos")(1))

 lObj.Move 4300,2000,1500,400
  lObj.SeguridadObjeto = 0
  lObj.BotonesMantenimiento=0
  lObj.ActivarScripts=True
  lObj.Visible = True
  gForm.Controls("botPers_Cobro").BotonAdd "COBRAR","botCobrar","",0,False,gcn.Obj.Objetos("Moneda").Icono1
  lObj.HabilitaBotones

End Sub
```
##### Autor: Daniel Ernesto Lutz Llano