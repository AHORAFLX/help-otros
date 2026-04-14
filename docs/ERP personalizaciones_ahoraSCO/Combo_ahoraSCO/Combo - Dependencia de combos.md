# Combo - Dependencia de combos

###

### Control Combo

Útil cuando queremos que el origen de datos (Sentencia sql) del combo, se filtre mediante el valor de otro control del formulario.
Pondremos el nombre del control que hace referencia al valor que queremos sustituir.

Advertiremos que filtraremos mediante dependencia [] y el campo dependiente lo pondremos entre llaves {}
Ejemlpo: Select Col1, Col2, Col3 from TABLA/VISTA [where Colx={NombreCampo}] order by Colx

Ver código ejemplo

Ejemplo:
Si queremos desplegar los contactos del objeto cliente:  
```sql
Select IdContactoObj, IdContacto, Nombre from VContactosAlbaranes [where IdCliente={IdCliente}] order by nombre
```

##### Autor: Daniel Ernesto Lutz Llano