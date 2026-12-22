# Formularios. Mensajes showMsgBox

###

### Formularios

Usaremos el proceso que incluimos en nuestra librería para dar mensajes a los usuarios de la aplicación.
En lo único que se diferencia con el msgbox nativo de vbScript, es que tenemos la posibilidad de indicar el formulario que lanza el mensaje, evitando que se quede el mensaje se quede por detrás.
Tipos
- msgbox con mensaje único
- msgbox de petición de confirmación
Declaración: gcn.obj.showMsgBox (Texto, [Buttons as VbMsgBoxStyle=0],[Title=""],[aParent as Object])

[](http://videos.ahora.es/ScriptSamples#125)

Ver código ejemplo

`resultado = gcn.obj.showMsgBox("El proceso ha fallado", vbAbortRetryIgnore+vbExclamation+vbDefaultButton2, "Atención: fallo de proceso",gcn.sesion.MainForm)`

#####

##### Autor: Daniel Ernesto Lutz Llano