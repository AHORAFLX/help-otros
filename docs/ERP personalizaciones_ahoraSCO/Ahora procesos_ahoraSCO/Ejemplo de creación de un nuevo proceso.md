# Ejemplo de creación de un nuevo proceso

###   

En la Tabla Ahora_Procesos insertamos un registro con estos valores:

  

<table border="1" cellpadding="2" cellspacing="2" width="522"><tbody><tr><td><p>IdAhoraProceso:</p></td><td><p>Ahora_Proceso_Ejemplo</p></td><td> </td></tr><tr><td><p>Librería:</p></td><td><p>ACMEExterno</p></td><td> </td></tr><tr><td><p>ClaseProc:</p></td><td><p>Procesos</p></td><td> </td></tr><tr><td><p>MetodoProc:</p></td><td><p>Metodo_Ejemplo</p></td><td> </td></tr><tr><td><p>IdTipo:</p></td><td><p>2</p></td><td><p>(Tipo Librería Rutinas)</p></td></tr></tbody></table>

 

  

Define un Ahora Proceso de nombre "Ahora_Proceso_Ejemplo" que ejecutará el método "Metodo_Ejemplo" en la clase "Procesos" en la librería "ACMEExterno".

  

En el proyecto que genera la librería ACMEExterno debe existir la clase "Procesos", generalmente estará implementada en un archivo "Procesos.cls", y allí debe estar implementado el método público "Metodo_Ejemplo":

  

En Procesos.cls:

  

    
    
```vb
Public Sub Metodo_Ejemplo   Dim lFrm As frmPersVentanaEjemplo   Set lFrm = New frmPersVentanaEjemplo   lFrm.Carga End Sub
```
En este ejemplo concreto, se instanciará un objeto "lFrm" de la clase "frmPersVentanaEjemplo", que será un formulario, y se llamará a su método "Carga". Este ejemplo es una típica llamada a abrir un formulario.

  

Para este ejemplo concreto debe existir el formulario, generalmente su código estará programado en un archivo "frmPersVentanaEjemplo.frm" en el proyecto que genera la librería, y en su implementación debe existir un método "carga" que implementa la apertura del formulario siguiendo los procedimientos del entorno Ahora:

  

En frmPersVentanaEjemplo.frm:

  

    
    
```vb
Public Sub Sub Carga   gCn.Obj.FormShow Me End Sub
```
Para ejecutar el Ahora Proceso que hemos creado podemos utilizar este comando:

  

    
    
```vb
gCn.AhoraProceso "Ahora_Proceso_Ejemplo", False
```
(el primer parámetro es el nombre y el segundo es un Booleano obligatorio)