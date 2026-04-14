# Utilidades SQL - Modificar el tamaño de la fuente del apartado 'Favoritos'

### Utilidades SQL

  

Modificar el tamaño de la fuente del apartado 'Favoritos' para permitir a los usuarios ver las descripciones completas de los nodos que contiene.

[ ](http://videos.ahora.es/ScriptSamples#144)

Ver código ejemplo

```vb
IF EXISTS(SELECT * FROM Pantallas_Configuracion_Scripts where libreria='AhoraObjLinks' and pantalla='frmFavoritos') begin
delete from Pantallas_Configuracion_Scripts where libreria='AhoraObjLinks' and pantalla='frmFavoritos'
end
go
insert into Pantallas_Configuracion_Scripts(IdEmpleado,Libreria,Pantalla,Codigo)
select -1,'AhoraObjLinks','frmFavoritos','

Sub Initialize()
Set tree = gForm.TreeFav.DameTree()
tree.Font.Size = 8

End Sub

GO

```
#####

##### Autor: Fernando Higuero Victoria