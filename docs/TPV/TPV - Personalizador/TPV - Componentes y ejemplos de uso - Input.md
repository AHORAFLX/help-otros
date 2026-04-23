# TPV - Componentes y ejemplos de uso - Input

El componente de tipo Input , se usa para crear controles interactivos para formularios/modelos con el fin de recibir datos del usuario. Hay disponible una amplia variedad de tipos de datos de entrada y widgets de control, que dependen del dispositivo y el usuario. El elemento Input es uno de los más potentes y complejos en el personalizador.

  

Es un componente que se puede localizar dentro de la sección componentes y con el nombre de Input.

  

![](../../docs_assets/images/RUViMjungAexYoJVKByRQ7Kdfbr8zuRuKA.png)

  

Una vez añadido al modelo, en la sección de parámetros se configura y se escoge el tipo de input que se va a configurar.

  

![](../../docs_assets/images/DfmB10uZ9SHFIKek4Xpp4NLdppTWbhIqSg.png)

  

  

A continuación y en orden de aparición, se explican los valores de la sección parámetros: 

  

Id: El Identificador del componente, se genera de forma automática al crearlo y no es editable.

Requerido: establece mediante un campo de tipo check si es un campo requerido o solo de lectura.

Descripción: descripción del componente, el valor aquí indicado se visualiza en el esquema del modelo.

Nombre: nombre del componente.

Valor: si se quiere indicar un valor por defecto.

Label: etiqueta.

Tipo: el tipo de Input que se va a escoger, al desplegar aparecen los siguientes tipos:

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 60.376%;"><img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043283581593" src="../../../docs_assets/images/y6P57wUSQAvuLdeOMxLF-0OTEzPnrOB7rQ.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto; display: block; float: none; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 236px;'/></td><td style="width: 39.4847%; vertical-align: top;"><ul><li dir="ltr">Texto</li><li dir="ltr">Número</li><li dir="ltr">Cantidad</li><li dir="ltr">Descuento</li><li dir="ltr">Precio</li><li dir="ltr">Teléfono</li><li dir="ltr">Email</li><li dir="ltr">Cod. Postal</li><li dir="ltr">NIF</li><li dir="ltr">URL</li><li dir="ltr">Contraseña</li><li dir="ltr">Fecha</li></ul><br/></td></tr></tbody></table>

 

  

Según el tipo de input que se haya escogido en el modelo se visualizará con un formateo diferente, es decir, si se eligen input de tipo precio, el campo quedará formateado con el número de decimales que se hayan indicado en el parámetro de TPV TPV_DECIMALES_PRECIO.

  

Si se ha escogido un input de tipo fecha, saldrá el control de tipo datapicker explicado en [este artículo.](TPV%20-%20Componentes%20y%20ejemplos%20de%20uso%20-%20Date%20time%20picker.md)