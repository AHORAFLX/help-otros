# Obj - Todo lo que debes saber sobre el control obj

###   

El objeto OBJ es un objeto encargado de administrar todos los objetos del sistema. Contiene una colección con todos los objetos definidos (colección de objetos de tipo Objeto). Con él, podremos también definir objetos simplemente indicándole un nombre único y la tabla a la que hace referencia (objeto virtual).

  

OBJ es un objeto de tipo Objetos.

  

Se accede a él mediante el objeto Conexión: gCn.OBJ

  

  

DameColeccion:

  

Descripción: Obtiene una colección de objetos que cumplan una condición. Si no encuentra ninguno, devuelve Nothing

Parámetros de entrada: Nombre de la colección de objetos (String), condición (Puede ser un Select, o una cláusula where, que, a su vez, puede contener una subselect) (String), indicar si se aplican los filtros (Booleano, opcional), indicar si se carga la colección (Booleano, opcional), indicar si se muestra el mensaje de que la colección tiene más elementos de los que puede presentar el árbol (Booleano, opcional).

Parámetros de salida: Objeto Colecciones.

  

Ejemplo:

  

    
    

```vb
Set lCol = gcn.Obj.DameColeccion("OrdenesCarga","WHERE IdOrden in select IdOrden from Ordenes_Carga where IdEstado = 0)",,False)

Set lSeg= gcn.obj.DameColeccion("Seguimientos", "WHERE idproyecto = '" & gForm.Controls("IdProyecto").text & "'" )

Sub  ejDameColeccion  
Set lCol = gcn.Obj.DameColeccion("Imagenes","WHERE Objeto = 'Articulo' And IdDocObjeto=" & gForm.Eobjeto.ObjGlobal.Propiedades("IdDoc")  ,True,True)   
If lCol Is Nothing Then      
MsgBox "No se han encontrado imágenes"    
Else     
lCol.Show    
End If  End Sub
```

DameObjeto:

Descripción: Obtiene un objeto en concreto
Parámetros de entrada: Nombre de la colección de objetos (String), condición (la cláusula WHERE puede contener una subselect) (String), indicar si se aplican los filtros (Booleano, opcional), indicar si se presenta la colección si se encuentra más de un objeto que cumpla la condición (Boleano, opcional)

Parámetros de salida: Objeto. Busca en la colección los que cumplan la condición. Si no encuentra ninguno devuelve Nothing

  

Ejemplo:


```vb
Set lobj=gcn.Obj.DameObjeto ("Facturas","WHERE IdFactura = " & lText)
gcn.Obj.DameObjeto ("Facturas","WHERE IdFactura = " & lText).show
Sub ejDameObjeto  sql= "Select * from VDocumentos where tabla like 'Articulo'  and iddocobjeto = "& gForm.Eobjeto.ObjGlobal.Propiedades("IdDoc")  
Set lrs = gCn.OpenResultSet (sql,2,3)  
If lrs.EOF  Then    
MsgBox "No hay documentos vinculados al artículo",vbinformation   
Exit Sub  
Else   MsgBox "A continuación, se mostrarán los documentos vinculados al artículo",vbinformation  
End If  
Do While Not lrs.EOF   
Set ldoc = gcn.Obj.Dameobjeto("Docs","WHERE id= '"& lrs("id") &"'",,False )   
ldoc.objeto.edita      
lrs.movenext  Loop  
lrs.Cerrar  
End Sub

```

DameObjStr:

Descripción: Obtiene una nueva instancia de un objeto o Iitem

Parámetros de entrada: La clase del objeto (String)

Parámetros de salida: Objeto

Ejemplo:

```vb
Set larticulo = gcn.Obj.DameObjStr("Articulo")

Sub Initialize()   
gForm.Botonera.ActivarScripts = True    
gform.Botonera.BotonAdd "PNuevo", "PNuevo", , 0, True, 123   
gForm.Botonera.HabilitaBotones 
End Sub  
Sub Botonera_AfterExecute(aBotonera, aBoton)   
If aBoton.Name = "PNuevo" Then    
Set lArticulo = gcn.Obj.DameObjStr("Articulo")    
If Not lArticulo Is Nothing Then      
lArticulo.Propiedades("IdArticulo") =  "VAR003"      
lArticulo.Propiedades("IdFamilia") =  "VAR"      
lArticulo.Propiedades("Descrip") = "Artículo creado por botón nuevo"      If Not lArticulo.Update  Then        
MsgBox "Error añadiendo Artículo"        
Exit Sub      
Else        
lArticulo.show     
End If      
MsgBox "Artículo creado correctamente.", vbinformation    
End If   
End If     
End Sub
Add:
```

Descripción: añade un nuevo objeto a la colección y comprueba si el objeto es de reciente creación y lo añade a la base de datos

Parámetros de entrada: Objeto a añadir

Parámetros de salida: Objeto

Ejemplo:

```vb
Set lSolicitud = gcn.Obj.Add("Solicitud")
Set lObj = gCn.Obj.DameObjStr("Solicitud") If Not lObj Is Nothing Then   
Set lSolicitud  = lObj.Add   'sentencias que se deban hacer tras añadir el nuevo objeto End If
Sub ejAddObjeto  
Set lObj = Gcn.Obj.DameObjStr("Articulo")     
If Not lObj Is Nothing Then       
Set lArticulo = lObj.Add       
'otras sentencias que se deseen hacer tras añadir el nuevo objeto             
lArticulo.Show      
Else       
MsgBox "No se ha podido añadir un nuevo artículo"     
End If 
End Sub

```
Formshow:

Descripción: Muestra el formulario indicado

Parámetros de entrada: Nombre del formulario a mostrar (Object), nombre del formulario padre (Object, opcional, por defecto Nothing), si se fuerza modal (Boolean, opcional, por defecto False), si se fuerza sin padre (Boolean, opcional, por defecto False), nombre del formulario principal (Objeto, opcional, por defecto Nothing)

Parámetros de salida: Devuelve True si se muestra correctamente, False en caso de no poder mostrar el formulario.

  

Ejemplo:
    
```vb
gcn.Obj.FormShow frmPersonalizado
```
HourglassAll:

Descripción: Muestra u oculta el reloj de arena en pantalla mientras se está ejecutando el script correspondiente.

Parámetros de entrada: Si está activo.

  

Ejemplo:

  

    
    
```vb
gcn.obj.HourglassAll True 'Aquí el código que se tenga que ejecutar gcn.obj.HourglassAll False
```
showMsgBox:

  

Descripción:Muestra un mensaje en una ventana de diálogo y espera a que el usuario pulse un botón. Se usará este método para sustituir al método nativo de VB Script, ya que este último no sabe quién es el formulario padre y se puede quedar detrás del formulario que lo invocó.

Parámetros de entrada:Mensaje a mostrar, Botones e iconos a mostrar, Título de la ventana de diálogo.

Los argumentos para los botones e iconos son los siguientes:

  

  

<table><tbody><tr><td>Constante</td><td>Valor</td><td>Descripción</td></tr><tr><td>vbOKOnly</td><td>0</td><td>Muestra únicamente el botón OK.</td></tr><tr><td>vbOKCancel</td><td>1</td><td>Muestra los botones Ok y Cancel.</td></tr><tr><td>vbAbortRetryIgnore</td><td>2</td><td>Muestra los botones Anular, Reintentar e Ignorar.</td></tr><tr><td>vbYesNoCancel</td><td>3</td><td>Muestra los botones Sí, No y Cancelar.</td></tr><tr><td>vbYesNo</td><td>4</td><td>Muestra los botones Sí y No.</td></tr><tr><td>vbRetryCancel</td><td>5</td><td>Muestra los botones Reintentar y Cancelar.</td></tr><tr><td>vbCritical</td><td>16</td><td>Muestra el icono de error crítico.</td></tr><tr><td>vbQuestion</td><td>32</td><td>Muestra el icono de pregunta.</td></tr><tr><td>vbExclamation</td><td>48</td><td>Muestra el icono de exclamación.</td></tr><tr><td>vbInformation</td><td>64</td><td>Muestra el icono de información.</td></tr><tr><td>vbDefaultButton1</td><td>0</td><td>El primer botón tiene el foco.</td></tr><tr><td>vbDefaultButton2</td><td>256</td><td>El segundo botón tiene el foco.</td></tr><tr><td>vbDefaultButton3</td><td>512</td><td>El tercer botón tiene el foco.</td></tr><tr><td>vbDefaultButton4</td><td>768</td><td>El cuarto botón tiene el foco.</td></tr></tbody></table>

 

  

Parámetros de salida: Devuelve el valor indicando qué botón ha sido pulsado. Si se pulsa la tecla de Escape, devuelve el mismo valor que si se pulsa Cancelar

  

<table><tbody><tr><td>Constante</td><td>Valor</td><td>Botón</td></tr><tr><td>vbOK</td><td>1</td><td>OK</td></tr><tr><td>vbCancel</td><td>2</td><td>Cancelar</td></tr><tr><td>vbAbort</td><td>3</td><td>Anular</td></tr><tr><td>vbRetry</td><td>4</td><td>Reintentar</td></tr><tr><td>vbIgnore</td><td>5</td><td>Ignorar</td></tr><tr><td>vbYes</td><td>6</td><td>Sí</td></tr><tr><td>vbNo</td><td>7</td><td>No</td></tr></tbody></table>

 

  

Ejemplo:

  

    
    
```vb
resultado = gcn.obj.showMsgBox("El proceso ha fallado", vbAbortRetryIgnore+vbExclamation+vbDefaultButton2, "Atención: fallo de proceso") 
Dim message 
Select Case resultado 
Case vbAbort   
message = "Se ha pulsado Cancelar"   'Aquí el código que se tenga que ejecutar Case vbRetry   
message = "Se ha pulsado Reintentar"   'Aquí el código que se tenga que ejecutar Case vbIgnore   
message = "Se ha pulsado Ignorar"   'Aquí el código que se tenga que ejecutar End Select
```