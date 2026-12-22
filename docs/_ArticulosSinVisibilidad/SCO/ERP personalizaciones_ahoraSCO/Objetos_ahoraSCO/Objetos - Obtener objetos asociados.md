# Objetos - Obtener objetos asociados

###

### Manipular objetos

Obtiene la colección de objetos asociados al objeto actual.
Los objetos se asocian mediante un registro en la tabla Objetos_Objetos. Dicha tabla tiene la estructura de Padre - Hijos.
Los objetos se asocian entre sí, mediante la clave del padre, siempre y cuando la clave del padre esté presente en la vista de la colección del hijo, y los campos se llamen igual. De lo contrario se debe definir una vista para el hijo que renombre el campo con el nombre del campo clave del padre.

lObjeto.Objetos("NombreColeccionHijaAsociada")

[](http://videos.ahora.es/ScriptSamples#70)

[](http://videos.ahora.es/ScriptSamples#70)

```vb
'mostrar la colección de pedidos asociada a un cliente
Set lObj = gcn.obj.dameObjeto ("Clientes", "Where IdCliente='0'")
set lColAsoc = lObj.Objetos("Pedidos")
lcolAsoc.show

'Crear un pedido de cliente desde su colección asociada, añadirle una línea y mostrar el pedido
sub CrearPedido
        Set lObj = gcn.obj.dameObjeto ("Clientes", "Where IdCliente='123'")
           if lObj is nothing then
               msgbox "El cliente no existe"
           exit sub
           end if
        set lPed = lObj.Objetos("Pedidos").add
        lPed.update
        set lLinea = lped.objetos ("Pedido_Lineas").add
                lLinea.propiedades("IdArticulo")='0'
                lLinea.propiedades("cantidad") = 10
                lLinea.Update
                lPed.show
end sub
```

##### Autor: Daniel Ernesto Lutz Llano