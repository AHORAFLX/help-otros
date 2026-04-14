# Objetos - Recorrer los objetos de una colección

###

### Manipular objetos

gcn.obj.damecoleccion("NombreCol", "Where....").objetos

Si tenemos que recorrer los objetos de la colección, hay una peculiaridad. Y es que si la colección tiene filtros asociados (tabla objetos_Filtros), creará una subcolección dentro de la misma, dependiendo de los elementos que devuelva la query. VER COLECCIÓN DE ALBARANES.
En el caso de que tenga filtros, devolverá una colección de colecciones. En caso contrario, una colección de objetos.

Ver código ejemplo

```vb
Sub Main()
 frmAux.Descargar 'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO.
 Dim lcol 'As AhoraSistema.Colecciones
 Dim lObj 'As AhoraSistema.IItem
 Set lcol = gcn.obj.damecoleccion("Albaranes","Where 1=1")
      If Not lcol Is Nothing Then
         For i = 1 To lcol.count
           If TypeName(lcol.objetos(i)) = "Collection" Then
             For Each lObj2 In lObj.Objetos(i)
              MsgBox lobj2.descripcion
              Next
           Else
              MsgBox lcol.item(i).descripcion
          End If
              Next
         End If
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano