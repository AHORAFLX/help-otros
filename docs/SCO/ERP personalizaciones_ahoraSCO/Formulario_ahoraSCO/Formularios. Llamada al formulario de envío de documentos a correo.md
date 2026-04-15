# Formularios. Llamada al formulario de envío de documentos a correo

###

### Formularios

Utilizaremos un ahora proceso para invocar el formulario de enviar documentos a correo
El proceso EnviarDocsACorreo recibe los siguientes parámetros:
- Objeto (object).
- Formulario padre (object).

Ver código ejemplo

```vb
--Llamada desde script de favoritos

Sub Main()
 frmAux.Descargar 'ATENCIÓN: DEBE ESTAR SIEMPRE QUE NO SE MUESTRE EL FORMULARIO.
 gcn.ahoraproceso "ENVIARDOCSACORREO",False,gcn.obj.dameobjeto("Clientes","Where IdCliente='0'"), gcn.sesion.mainform
End Sub

--LLamada desde un formulario de objeto normal.
 sub show
 gcn.ahoraproceso "ENVIARDOCSACORREO",False,gform.Eobjeto.objglobal, gform
end sub
```
#####

##### Autor: Daniel Ernesto Lutz Llano