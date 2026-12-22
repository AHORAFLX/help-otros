# Formulario de mantenimiento con vistas y control de filtrado de grid

###

#### Formulario de Mantenimiento

Los formularios de mantenimiento no son únicamente capaces de acceder a tablas, sino que también es posible hacer que muestren los datos devueltos por una vista.

[](http://videos.ahora.es/ScriptSamples#2)

Ver código ejemplo

```vb
Sub Main()
      frmAux.Descargar 'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO.
      Set lFrm = gcn.ahoraproceso ("NewFrmMantenimiento",False,gcn)
      lfrm.Form.NombreForm = "frmMantPers_ArticulosAlt"
 With lFrm.Grid("Articulo alternativos") ' NO_TRADUCIR_TAG
 .Agregar = True
 .Editar = True
 .Eliminar = True
 .CargaObjetos = False
 .EditarPorObjeto = False
 .Grid.HeadLines = 2
 .AgregaColumna "IdArticulo", 2500, "IdArticulo", False,"Select IdArticulo,IdArticulo IdArt, Descrip from Articulos order by Idarticulo"
 .AgregaColumna "DescripArt", 2000, "Descripción",False
 .AgregaColumna "IdArticuloAlt", 2500, "Art. Alt.",False,"Select IdArticulo,IdArticulo IdArt, Descrip from Articulos order by Idarticulo"
 .AgregaColumna "DescripArtAlt", 2000, "Descripción",True
 .From = "VPers_Articulos_Alternativos"
 .Where = ""
 '.Campo ("@Descrip").Sustitucion = "Select Descrip from Articulos where IdArticulo=@IdArticuloAlt"
 '.ColumnaEscalada = "@Descrip"
 .campo ("IdArticulo").Coleccion = "Articulos"
 .campo ("IdArticulo").ColeccionWhere = "Where IdArticulo = @IdArticulo"
 '.campo ("@Descrip").Coleccion = "Articulos"
 '.campo ("@Descrip").ColeccionWhere = "Where IdArticulo = @IdArticuloAlt"
 .OrdenMultiple = "IdArticulo"
 .RefrescaSinLoad = True

 .Refresca = True
 End With
      lFrm.MuestraFiltro("Articulo alternativos") = True
      lFrm.Form.Caption = "Artículo alternativos "
      lFrm.Carga , False, 4
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano