# Formulario de mantenimiento Básico

###

### Formulario de Mantenimiento

Llamamos formulario de mantenimiento básico a un formulario con un grid, que sirve para mantener una tabla sencilla, con pocos campos y ningún tipo de complejidad añadida.
Con esta herramienta podremos acceder a los registros de una tabla, ya sea para consulta o editar la información. Se programa en cuestión de unos pocos minutos. Es sumamente útil para mantenimiento de tablas de maestros o tipos.
Ejemplos como éste tenemos en toda la aplicación, sobre todo si echamos un vistazo a nuestro menú de mantenimiento de tipos. Por ejemplo mantenimiento de tipos de artículos, o Idiomas.

Ver código ejemplo

```vb
Sub Main()

   frmAux.Descargar 'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO.
     Set lFrm = gcn.ahoraproceso ("NewFrmMantenimiento",False,gcn)
     lfrm.Form.NombreForm = "Pers_frmMant_Idiomas"
   With lFrm.Grid("Idiomas") ' NO_TRADUCIR_TAG
         .Agregar = True
         .Editar = True
         .Eliminar = True
         .CargaObjetos = False
         .EditarPorObjeto = False
         .Grid.HeadLines = 2
         .AgregaColumna "IdIdioma", 2500, "Id.Idioma", False
         .AgregaColumna "Descrip", 2500, "Descripción",False
         .From = "Idiomas"
         .Where = ""
         .ColumnaEscalada = "Descrip"
         .OrdenMultiple = "Descrip"
         .RefrescaSinLoad = True
         .Refresca = True
   End With
         lFrm.Form.Caption = "Mantenimiento de Idiomas "
         lFrm.Carga , False, 4
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano