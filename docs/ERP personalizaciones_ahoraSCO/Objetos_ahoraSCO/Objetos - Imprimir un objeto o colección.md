# Objetos - Imprimir un objeto o colección

###

### Manipular objetos

Imprime el objeto previamente obtenido o creado mediante código.
Definición:
Item.Objeto.Imprimir [listado] as string, [ver] as Byte

Colección
Item.Imprimir [listado] as string, [ver] as Byte

* Listado: Referencia al campo "Listado" de la tabla ceesi_listados del objeto/colección
* Ver: 0-selector de listados; 1-Presentación en pantalla; 2-Envío a impresora

[](http://videos.ahora.es/ScriptSamples#69)

Ver código ejemplo

```vb
'Ejemplo 1. Abre el formulario de selección de listados para un pedido
set lObjeto = gcn.obj.dameObjeto ("Pedidos", "Where idpedido=12345")
if not lObjeto is nothing then
 lObjeto.Imprimir
end if
'Ejemplo 2. Abre un listado de los disponibles en el objeto. Debemos hacer referencia a la propiedad "Listado" (en tabla ceesi_listados)
gcn.obj.dameObjeto ("Pedidos", "Where idpedido=12345").Objeto.imprimir "Pedido de cliente"
'Ejemplo 3. Abre la presentación directamente sin pasar por el selector
gcn.obj.dameObjeto ("Albaranes", "Where IdAlbaran=1").Objeto.imprimir "Albaran1",1
'Ejemplo 4. Envía el listado directamente a la impresora desde la impresión de la colección
gcn.obj.dameColeccion ("Albaranes", "Where IdAlbaran<>0").imprimir "albaranes1",2
```

##### Autor: Daniel Ernesto Lutz Llano