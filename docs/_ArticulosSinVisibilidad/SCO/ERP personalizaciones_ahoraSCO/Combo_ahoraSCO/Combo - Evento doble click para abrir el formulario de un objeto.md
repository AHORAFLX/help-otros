# Combo - Evento doble click para abrir el formulario de un objeto.

###

### Control Combo

El evento "doble click" no está accesible para su captura, pero sí que se puede activar/personalizar configurando las propiedades del combo "Coleccion" y "ColeccionWhere".
En la propiedad "Coleccion" le pondremos la colección donde debe buscar el objeto
En la propiedad "ColeccionWhere" indicaremos cómo debe construir la sentencia where, indicando con un prefijo "@", el control del formulario donde recojer los valores.

Ver código ejemplo

En el formulario Artículos, configuraremos el combo de proveedor preferencial para que al hacerle doble click nos abra el formulario de proveedor.
Lo mismo con el almacén.
Los campos @ hacen referencia al nombre del control, y en el momento de abrir el objeto sustituirá el @xxxx por el dato contenido en ese control.

```vb
Sub Show()
     gForm.Controls("IdProveedorPreferencial").coleccion = "Proveedores"
     gForm.Controls("IdProveedorPreferencial").coleccionwhere = "Where IdProveedor=@IdProveedorPreferencial"
     gForm.Controls("IdAlmacenPref").coleccion = "Almacenes"
     gForm.Controls("IdAlmacenPref").coleccionwhere = "Where IdAlmacen=@IdAlmacenPref"
End Sub
```
##### Autor: Daniel Ernesto Lutz Llano