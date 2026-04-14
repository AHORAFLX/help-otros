# Menú - Pulsar (Por código) un ítem del menú

### Control Menú

Mediante esta línea, lanzamos las mismas acciones que se lanzarían al hacer click en el menú indicado.  
  
Útil si queremos hacer, automáticamente, lo mismo que hace algún ítem de menú.


```vb
'Alternativa 1  
gForm.Controls(nombreMenu).ColTools(indiceItem).menu.Execute
'Alternativa 2
gForm.Controls(nombreMenu).Tools(NombreItem).menu.execute`
```

##### Autor: Pablo Pellicer