# Objetos - Crear un nuevo objeto

###

### Manipular objetos

La forma habitual de crear un objeto es utilizando la función dameObjStr.
Otra forma de crear un objeto es a partir de uno existente o de una colección

Este código permite crear un nuevo objeto del tipo indicado.

set nuevoObj = gCn.obj.DameObjStr("nombreObjetoDeseado")

```vb
'Crear un objeto con la función dameObjStr
set nuevoObj = gCn.obj.DameObjStr("nombreObjetoDeseado")
'Crear un objeto a partir de otro objeto existente
set lNuevoCli = gcn.obj.dameobjeto("Clientes", "Where IdCliente='0'").add
'Crear un objeto a partir de su colección
set lNuevoCli = gcn.obj.dameColeccion("Clientes", "Where IdCliente='0'").add
lnuevoCli.propiedades ("Cliente") = "soy nuevo cliente"
lNuevoCli.show
'Abrir el formulario de objeto nuevo, mediante una colección sin registros.
gcn.obj.DameColNothing ("Clientes").add.show
```

##### Autor: Daniel Ernesto Lutz Llano