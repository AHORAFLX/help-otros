# Botonera - Pulsar un botón por código

Control Botonera

Emular el evento click de un botón mediante código.
Útil cuando queremos que se dispare una acción y luego forzar a que pulsen un botón.

Ver código ejemplo

```text
'Opción 1
       gForm.Controls("Botonera").botonexecute ("botGuardar")

'Opción 2
       gForm.Controls("Botonera").coltools("I" & "botGuardar").menu.execute
```
#####

##### Autor: Daniel Ernesto Lutz Llano