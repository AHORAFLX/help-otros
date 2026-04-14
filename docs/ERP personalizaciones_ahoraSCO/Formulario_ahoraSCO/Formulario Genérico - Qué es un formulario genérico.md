# Formulario Genérico - Qué es un formulario genérico

### 

### Formulario Genérico

El formulario genérico permite crear un nuevo formulario de forma similar al formulario auxiliar.  
  
Sin embargo, su principal ventaja radica en que no es necesario rellenarlo mediante código (como sí sucede con el formulario auxiliar), ya que es posible abrir el configurador de pantallas (Control+F10) para crear y configurar los controles desde código o asistente, lo que facilita su utilización por parte de los implantadores.

  

Ver código ejemplo

```vb
' Para abrir  
gcn.ahoraproceso "AhoraScripts.AbrirFrmGenerico", False, "nombreFrm", gcn.sesion.MainForm ,True
' Para instanciar (disponible a partir de la versión 4.0)
set lObjFrm = gcn.ahoraproceso ("AhoraScripts.DameFrmGenerico", False ,True)
lObjFrm.carga "Pers_NombreForm"
'-->definición de carga Public Sub lObjFrm.carga (aNombreForm as string, optional aFormularioPadre as objet = nothing, optional aModal = true)
```

##### Autor: Pablo Pellicer
```