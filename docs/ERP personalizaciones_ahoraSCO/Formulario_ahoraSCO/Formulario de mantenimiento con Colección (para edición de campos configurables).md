# Formulario de mantenimiento con Colección (para edición de campos configurables)

###

#### Formulario de Mantenimiento

Permite la edición de los objetos del ERP, mediante un grid.
Esto permite que podamos ver y editar en 2 tablas, la tabla de objeto y la de sus configurables.

La clave de esta configuración radica en establecer la propiedad.EditarPorObjeto = True y "setear" una colección en la propiedad colección.

EditarPorObjeto = True ' El guardado de los datos se hace a través del objeto.
Set.Coleccion = gcn.Obj.dameColeccion ("Articulos", "where IdArticulo <> ''") ' Cargar una colección ya filtrada

ADEMÁS:
Set.Coleccion = gcn.Obj.dameColNothing ("Articulos") ' carga una colección vacía. Es más rápido y útil si quiero cargar una grid sin datos para que el filtrado lo haga el usuario..CargaObjetos = False ' Estando a false, me permite modificar los campos FROM y WHERE del grid.

Ver código ejemplo

```vb
Sub Main()
    frmAux.Descargar 'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO.
    Set lFrm = gcn.ahoraproceso ("NewFrmMantenimiento",False,gcn)
    lfrm.Form.NombreForm = "frmMantPers_Articulos"
 With lFrm.Grid("Articulos")' NO_TRADUCIR_TAG
    .Agregar = False
    .Editar = True
    .Eliminar = False
    .CargaObjetos = False
    .EditarPorObjeto = True
 Set .Coleccion = gcn.Obj.dameColeccion ("Articulos", "where IdArticulo <> ''")
    .Grid.HeadLines = 2
    .AgregaColumna "IdArticulo", 2500, "IdArticulo", True,"Select IdArticulo,IdArticulo IdArt, Descrip from Articulos order by Idarticulo"
    .AgregaColumna "Descrip", 2000, "Descripción",True
    .AgregaColumna "Alto", 2000, "Alto",False
    .AgregaColumna "Ancho", 2000, "Ancho",False

 .From = "VDLG_Articulos"
 .Where = ""
 .campo ("IdArticulo").Coleccion = "Articulos"
 .campo ("IdArticulo").ColeccionWhere = "Where IdArticulo = @IdArticulo"
 .OrdenMultiple = "IdArticulo"
 .RefrescaSinLoad = True
 .Refresca = True
 End With
 lFrm.MuestraFiltro("Articulos") = True
 lFrm.Form.Caption = "Artículos"
 lFrm.Carga , False, 4
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano

[](Formulario%20de%20mantenimiento%20con%20Colección%20(para%20edición%20de%20campos%20configurables).md "Teclas de acceso rápido")