# Menú - Agregar Item

### 

### Control Menú

Agrega un item nuevo al menú especificado.  
  
Parámetros:  
Caption (STRING): Texto que se muestra  
Id (STRING): Nombre interno  
Padre (STRING): Nombre del menú del que cuelga el ítem. Si está vacío, se está creando un ítem padre.  
TipoBoton  
NuevoGrupo (BOOLEAN): Indica si debe aparecer una línea separadora arriba de este ítem.  
Before (STRING): Si lo rellenamos, estamos indicando que el ítem que está siendo creado irá antes del ítem especificado.  
ResID (INTEGER): IdIcono

  

`aMenu.MenuItemAdd Caption, Id, (Padre), TipoBoton, NuevoGrupo, (Before), (ResID)`

#####   

##### Autor: Pablo Pellicer