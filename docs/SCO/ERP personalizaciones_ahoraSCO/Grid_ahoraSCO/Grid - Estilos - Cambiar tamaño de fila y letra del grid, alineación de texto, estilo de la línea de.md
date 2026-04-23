# Grid - Estilos - Cambiar tamaño de fila y letra del grid, alineación de texto, estilo de la línea de pie (totales), etc. Control Grid

###

- Para cambiar el tamaño de la fila utilizaremos la propiedad.grid.RowHeight 

- Para cambiar el tamaño de letra utilizaremos la propiedad campo("nombrecampo").column.style.font.size = 25 

- Para cambiar el estilo del pie de columna (por ejemplo si hay totales) accederemos a las propiedades de la columna footerStyle gForm.Controls("grdLineas").campo("Cantidad").Column.footerStyle.font.bold=True 

- Para cambiar la alineación (Alignment) de texto de una columna: 

```vb
Sub Show () 
'Centrar el gform.controls("grdLineas").campo("IdArticulo").Column.Alignment=2 
'dbgCenter 
End sub 
```

Nota: Para más información sobre propiedades de estilos como pueden ser la fuente, negrita, etc. Consulta la guía del fabricante Teniendo en cuenta que el modelo de estilo es similar a Microsoft Word y Excel. [http://helpcentral.componentone.com/nethelp/truedbgrid8/howtousestyles.html](http://helpcentral.componentone.com/nethelp/truedbgrid8/howtousestyles.html) A Style object is a combination of font, color, picture, and formatting information comprising the following properties

Ver código ejemplo

```vb
'Crearemos un grid en un formulario de mantenimiento con el ejemplo citado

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
             .Grid.HeadLines = 3

             .AgregaColumna "IdIdioma", 2500, "Id.Idioma", False
             .AgregaColumna "Descrip", 2500, "Descripción",False
             .grid.RowHeight = .grid.RowHeight * 3

             'Cambiamos el estilo de las filas del grid
             .campo("IdIdioma").column.style.font.bold = True
             .campo("IdIdioma").column.style.forecolor = vbBlue
             .campo("Descrip").column.style.font.size = 25

             '.campo("IdIdioma").RowHeight = 1000
             .campo("Descrip").Column.Alignment=2 'dbgCenter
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
##### Autor: Daniel Ernesto Lutz Llano

[](Grid%20-%20Estilos%20-%20Cambiar%20tamaño%20de%20fila%20y%20letra%20del%20grid,%20alineación%20de%20texto,%20estilo%20de%20la%20línea%20de.md "Teclas de acceso rápido")