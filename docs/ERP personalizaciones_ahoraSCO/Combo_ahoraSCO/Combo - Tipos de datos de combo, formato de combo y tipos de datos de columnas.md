# Combo - Tipos de datos de combo, formato de combo y tipos de datos de columnas.

###

### Control Combo

Las principales propiedades de los controles, aquellas que aparecen en el asistente de programación, están almacenadas en tablas. Se puede consultar las tablas Ahora_Controles_Propiedades_Controles (Propiedades de cada control), Ahora_Controles_Propiedades (Establece una categoría de propiedad), Ahora_Controles_Propiedades_Valores (los valores disponibles para una propiedad de control)

Los tipos de datos y formatos de un combo, están definidos en la tabla Ahora_Controles_Propiedades_Valores.
- Los valores diponibles para definir el tipo de dato de un combo son:
Date
Moneda
NIF
Numeric
String
- Los valores diponibles para definir el formato de dato de un combo son:
Con 1 decimal
Con 2 decimales
Con 3 decimales
Con 4 decimales
Con 5 decimales
Con 6 decimales
Euros
Fecha Año Completo - 31/12/1988
Fecha Corta - 31/12/88
Fecha Mediana - 31-Dic-88
Hora Corta - 17:30
Letra delante
Letra detras
Mayusculas
Mayusculas y Minusculas
Pesetas
Sin decimales
- Los valores diponibles para definir el tipo de dato de una columna de un combo son:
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

Ejemplo: Definir un combo con el tipo de dato numérico de 2 decimales

```vb
Gform.Controls ("micontrolcombo").TipoDato = "Numeric"
Gform.Controls ("micontrolcombo").Formato = "Con 2 decimales"

```

Ejemplo: Definir un combo con una SQL cuyas columnas sean tipos de datos diferentes, una string y otra numérica con 2 decimales. Me enseñará una descripción, pero guardará un dato decimal definido en la columna 2.

```vb
set lControl = gForm.Controls.Add("AhoraOCX.ComboUsuario", "Pers_MiControlCombo", Gform.controls("TabDatos"))
With lControl
             .C1Nombre = "Descrip"
             .C1TipoDato = 8
             .C1Anchura = 3000
             .C2Nombre = "FactorMultiplicar"
             .C2TipoDato = 5
             .C2Anchura = 800
             .CActiva = 2
             .NColumnas=2
             .Descripcion="Select Descrip, FactorMultiplicar from VistaOTabla order by Descrip"
             .Formato = "Mayusculas y Minusculas"
             .TipoDato = "String"
             .ObjOrigen = "EObjeto"
             .ObjPOrigen = "PropiedadDeObjeto"
             .visible = True
             .CaptionVisible = True
             .CaptionControl = "CaptionEtiqueta"
             .CaptionWidth = 1800
             .Enabled = True
             .CaptionLink = true
             .move 0,0,1800,300
             .AplicaEstilo
             .TabStop=True
             .TabIndex = 25
End With
```
##### Autor: Daniel Ernesto Lutz Llano

[](Combo%20-%20Tipos%20de%20datos%20de%20combo,%20formato%20de%20combo%20y%20tipos%20de%20datos%20de%20columnas.md "Teclas de acceso rápido")