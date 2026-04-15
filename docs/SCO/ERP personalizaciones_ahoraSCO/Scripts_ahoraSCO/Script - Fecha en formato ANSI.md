# Script - Fecha en formato ANSI

###

### Scripts varios

Útil cuando obtenemos una fecha y la queremos formatear para establecer instrucciones en sentencias SQL

[](http://videos.ahora.es/ScriptSamples#139)

Ver código ejemplo

```text
lFechaStr =( Year(D)*100 + Month(D) )*100 + day(D)
'otra Forma:
lFechaStr = Year(CDate (lFechaI)) & Right("00" & Month(CDate (lFechaI)),2) & Right("00" & day(CDate (lFechaI)),2)
```
#####

##### Autor: Daniel Ernesto Lutz Llano