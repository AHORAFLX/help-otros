# Mover formulario

### 

###   

#### Formularios

Se permite mover y/o redimensionar un formulario  
```vb
formulario.move PosiciónHorizontal, PosiciónVertical], [dimensionAncho], [dimensionAlto]
```
[ ](http://videos.ahora.es/ScriptSamples#31)

Ver código ejemplo

  

```vb
formulario.move PosiciónHorizontal, PosiciónVertical], [dimensionAncho], [dimensionAlto] 
'Ejemplo de maximizar un formulario DDA
sub Initialize ()
gform.move gform.Left - (gform.width*1.5 - gform.width)/2, gform.Top - (gform.height *1.5 - gform.height )/2, gform.width*1.5, gform.height * 1.5
end sub
```
#####   

##### Autor: Pablo Pellicer