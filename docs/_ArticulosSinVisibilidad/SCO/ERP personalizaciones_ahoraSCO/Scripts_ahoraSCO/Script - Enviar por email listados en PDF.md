# Script - Enviar por email listados en PDF

###   

### Scripts varios

  

Guardar en PDF un listado y enviarlo por email.  
Como se han reportado fallos en el envío automático, se recomienda para estos casos, usar el módulo de efactura. Hay documentación en el apartado de manuales.  
  
1- Manejo de archivos mediante FSO (file system Object)  
2- Enviar listado a PDF y obtener la ruta del archivo mediante ahoraProceso "ListadoAPDF"  
3- Enviar Email con el PDF adjunto mediante ahoraProceso "Enviar_Correo"  
Atención  
el parámetro para que no abra el correo por cada envío funciona dependiendo de la versión de Windows y Outlook que tenga el cliente  
· W8 + Outlook 2013 --> OK  
' W10 + Outlook 2013 --> Puede no enviar directamente dependiendo del Service Pack
· W10 (v.1607) + Outlook 2013 32 bits (15.0.4875.1000) --> MAL  
· W8 + Thunderbird --> OK  
· W2008 Server + Outlook 2010 --> MAL  
· W7 + Outlook 2010 --> MAL  
  
……. Y el resto de las combinaciones hay que irlas probando y reportando 

  

Ver código ejemplo

```vb
Sub Enviar_Tarifas  
lRutaDestino = "C:\Clientes\Ahora\Envios\"
lfileName = ""
lIdDocListado = 3065
lIdActualizacion = gForm.Controls("IdActualizacion")
lsql = "Select IdActualizacion, IdCliente from vPers_Tarifas_Actualiza_Cli_Consum_Arti "
lsql = lsql + "where IdActualizacion = '"& lIdActualizacion &"' "'And Tarifa_Personalizada = 1 And IdAccion = 3 "
lsql = lsql + "group by IdActualizacion, IdCliente order by IdCliente "
Set lRs_EnviaTarifas = gcn.OpenResultset(lsql)
Do While Not lRs_EnviaTarifas.EOF
lIdCliente = lRs_EnviaTarifas("IdCliente")

Set lObj = gcn.Obj.dameobjeto("Plantas", "Where IdCliente = '"& lIdCliente &"'")
gcn.ahoraproceso "ListadoAPDF",False,lIdDocListado, "Where Clientes_Datos.IdCliente = '"& lIdCliente &"'",lObj, lFileName

'Renombro el fichero
Set fso = CreateObject("Scripting.FileSystemObject")
FicheroOrigen = left(lFileName,36) & mid(lFileName,38,50)
lNombreFichero = gcn.Damevalorcampo("select left(Cliente,25) from Clientes_Datos where IdCliente = '"& lIdCliente &"'")
lFicheroDestino = lIdActualizacion & "_" & lIdCliente & "_" & lNombreFichero & ".PDF"
FicheroDestino = lRutaDestino & lFicheroDestino

' Copio el fichero en la Ruta nueva
fso.CopyFile FicheroOrigen, FicheroDestino

' Booro el fichero origen
fso.DeleteFile FicheroOrigen

'Lo envio por email Con los siguientes parámetros:
'gCn As Conexion,
'aPrevisualizar As Boolean,
'aUsuario As String,
'Optional aAsunto As String,
'Optional aDetalle As String,
'Optional aArchivo As String,
'Optional aRutaArchivo As String,
'Optional aCopia As String,
'Optional aCopiaOculta As String

lE_Mail = gcn.damevalorcampo("select top 1 E_Mail from Clientes_Contactos where IdCliente = '"& lIdCliente &"' and Nombre = 'TARIFA'")
lAsunto = gcn.Damevalorcampo("select Asunto_Correo from ceesi_Listados where iddoc = '"& lIdDocListado &"'")
lDetalle = gcn.Damevalorcampo("select Contenido_Correo from ceesi_Listados where iddoc = '"& lIdDocListado &"'")
lArchivo = FicheroDestino

gCn.AhoraProceso "Enviar_Correo", False, gCn, False, lE_Mail, lAsunto, lDetalle, "nada", lArchivo
lRs_EnviaTarifas.MoveNext
Loop
End Sub
```


##### Autor: José Ramón Ramos Armesto

  

[](../../../../SCO/ERP%20configuración%20por%20Ctrl+%20F10/Documentación%20versiones%20anteriores/Script%20-%20Enviar%20por%20email%20listados%20en%20PDF.md)
