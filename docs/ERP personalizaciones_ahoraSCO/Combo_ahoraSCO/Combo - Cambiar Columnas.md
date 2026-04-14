# Combo - Cambiar Columnas

###   

### Control Combo

Con estos parámetros, se permite cambiar las columnas del desplegable, e indicar cuál se utiliza como el valor "real" del combo.  
Podemos utilizar las columnas 1, 2 y 3 (C1, C2 y C3). Y el orden va de acuerdo a la select que hayamos definido.  
  
  
--- Los valores diponibles para definir el tipo de dato de una columna de un combo son:  
0 Variant  
11 Boolean  
17 Byte  
2 Entero  
3 Long  
4 Simple  
5 Doble  
6 Moneda  
7 Fecha  
8 Texto

Ver código ejemplo

  

`With aCombo`

` ' Parámetros de la columna 1`

` .C1Nombre = "NombreC1"`

` .C1TipoDato = IndiceTipoDato`

` .C1Anchura = TamañoAncho  
`

  

` .NColumnas = {1,2,3}`

` .CActiva = {1,2,3}  
```vb
End With
```
`

##### Autor: Pablo Pellicer