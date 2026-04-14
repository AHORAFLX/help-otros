# Script - Abrir formulario de información de explotación de artículo

### Scripts varios

Utilizar AHORA PROCESO DameArticulos_Info para abrir formulario de explotación de artículo

Ver código ejemplo

```vb
Sub Main()
      frmAux.Descargar 'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO.
      Set lart = gcn.obj.dameobjeto("Articulos","Where IdArticulo='0'")
      gCn.AhoraProceso "DameArticulos_Info", False, "Articulos", lart.propiedades("IdArticulo"), lart.Propiedades("IdDoc")
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano