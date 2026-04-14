# Combo - Modificar la consulta SQL de un combo

### 

### Control Combo

  

Modifica la consulta SQL que sirve para rellenar el combo.  
Dependerá de los parámetros NColumnas (que determina cuántas columnas tendrá el combo) y CActiva (que determina cuál corresponde al valor que realmente deseamos seleccionar, comúnmente la clave primaria)

  

Ver código ejemplo


```vb
' Si el número de columnas es diferente, se cambia la consulta acordemente.  
VARIABLE_COMBO.Descripcion = "select COLUMNA1, COLUMNA2 from TABLA"
```

##### Autor: Pablo Pellicer