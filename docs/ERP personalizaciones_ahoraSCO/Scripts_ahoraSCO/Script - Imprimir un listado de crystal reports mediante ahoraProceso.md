# Script - Imprimir un listado de crystal reports mediante ahoraProceso

###

### Scripts varios

Llamaremos al ahoraProceso "ImprimirFichero"

Parámetros:

1- Conexión (Object)
2- Objeto (Object)
3- Path (String): Ruta especificada en la tabla ceesi_listados.
4- Optional Descripcion (String)
5- Optional Where (String)=""
6- Optional Ver (Byte) = 0: 1-Presentación; 2-Enviar a impresora
7- Optional ParentForm (Object) = Nothing

Ver código ejemplo

```vb
Sub Initialize()
 gForm.Controls("Botonera").Activarscripts = True
 gForm.Botonera.Boton("botImprimir").Visible=True
End Sub

 Sub Botonera_AfterExecute(aBotonera, aBoton)
 If aBoton.Name = "botImprimir" Then
 gCn.AhoraProceso "ImprimirFichero", False, gCn, Nothing, "CLIENTES\Albaran Valorado de Cliente.rpt","","WHERE Albaranes_Cli_Cab.IdAlbaran = 1"
 End If
End Sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano