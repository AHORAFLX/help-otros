# Definición y modificación de balances

Para definir nuevos balances o modificar los existentes dentro de AHORA ERP, es necesario abrir la pantalla de “Definición de Balances”. Para acceder a ella, se deben seguir los siguientes pasos: “Inicio” - “Menú” – “Gestión Contable” – “Definición de Balances”.

  

![](../../../../docs_assets/images/UM6YfPJ0Tl7O98ottEbNRPHvnCHCYEfWEg.png)

_Acceder a la pantalla “Definición de Balances”_

  

  

Una vez abierto el asistente de definición de balances, la pantalla se divide en dos partes. En la zona superior se gestionan los balances y la forma de cálculo de sus líneas.

  

  

![](../../../../docs_assets/images/nUU4K81SsdYTEfgv0UW1aINR-8e0MX6Ebw.png)

_Asistente para definición de balances_

  

  

En la zona inferior figuran las líneas que componen cada uno de los balances que se está definiendo o modificando.  _(Ejemplo de imágenes del balance de situación)_

  

Volviendo a la parte superior, podemos ver el identificador del balance. Es decir, su  _Id_ , la  _descripción_ del mismo, sus  _características_ (EFE: EOAF,) y si se aplica o no un orden de cálculo especial en sus líneas.

  

¿Check “EOAF” para qué sirve? EOAF: Estado de origen y aplicación de fondos

Dado que nos podemos configurar nuestros balances, podemos utilizar esta opción para definir un balance “Estado de origen y aplicación de fondos”, aunque en la configuración

estándar éste no existe. Es un tipo de balance que ya no se suele utilizar, pero si es necesario, dispondremos de esta opción.

  

¿Qué implica “Aplicar Orden” en un balance?

  

  
  

![](../../../../docs_assets/images/RMf-rAbAiz9duPs-rxekSDDGkb64wAiOQA.png)

_Pasos para “Aplicar Orden” especial de cálculo_

  

  

Si se va aplicar un orden especial de cálculo en las líneas de un balance, habrá que marcar el check en “Aplicar Orden”. Al pulsar sobre el botón “Orden de Cálculo” se mostrará un formulario de orden de cálculo en el cual seleccionaremos qué orden queremos que tengan las líneas. 

  

![](../../../../docs_assets/images/kGXYzb3GrYVHhfz101J3ID36Vf7lemIguQ.png)

 _Realizar cambios de orden de cálculo_

  

  

Si queremos que una línea se calcule antes que otra, tendremos que subirla o bajarla en función de su orden de cálculo. Para que este orden se aplique, se debe “Aceptar” y “Guardar” el nuevo orden establecido. Una vez aceptado el nuevo orden de cálculo, se podrán visualizar los cambios definidos donde, además, deberemos aplicar la opción de “Actualizar” en el balance.

  

El siguiente paso es seleccionar un balance ya definido. Para ello, en la pantalla superior del formulario “Id”, seleccionaremos cualquiera de los balances ya existentes. Aquí la Id actúa como una clave (un identificador con una descripción más extendida), y en función del balance elegido, se mostrarán unas líneas u otras en la parte inferior.

  

  

![](../../../../docs_assets/images/8-gzCcZPLqZ3EsUsnyDKNFhNkQA0ZuJkyg.png)

_Balances especiales “EFE” estado de flujos de efectivo_

  

  

  

Si observamos la fórmula, ya no se compone como una formula normal, sino que en realidad es un proceso o  _stored procedure_ que recibe unos parámetros (cuentas de la base de datos).

  

Vamos a seguir con el asistente principal del balance y todas las opciones que ofrece.

  

Entre las múltiples opciones que ofrece la pantalla superior del balance, la primera botonera permite crear un nuevo balance desde cero, eliminar uno ya existente, modificar el orden de cálculo de las líneas y la descripción del balance, copiar un balance para hacer uno nuevo en base a uno ya existente, y/o establecer la empresa en la cual estará disponible el balance (una específica o todas en caso de multiempresa).

  

  

![](../../../../docs_assets/images/YWwqeB9XyJewyT_rT2VZMIhUkiwe2phUZA.png)

_Opciones que ofrece la pantalla superior del balance_

  

  

  

En la cabecera, la opción con nomenclatura “Empresa” establece la empresa especifica de vinculación o todas. Permite relacionar el balance con la contabilidad de una o de todas las empresas.

  

  

![](../../../../docs_assets/images/knRmAKIvaGtKs1__Q37Da3MZXZkSBXRGWQ.png)

_Definir la empresa de vinculación de un balance_

  

  

![](../../../../docs_assets/images/P6E2Xn7hJMB0y61JrIDvC3vw4zlu3QAMjQ.png)

 _Las opciones de línea de la zona superior del formulario_

  

  

  

En la zona superior del formulario del balance podemos ver la descripción de la línea. En caso de necesitarla, podremos modificarla y, tras ello, seleccionar la opción “Guardar” y “Actualizar” los cambios.

  

También podemos visualizar la clave asociada, la fórmula para la línea en concreto y cómo vamos mostrarla en el balance (en negrita ,  _cursiva_ ,  _subrayado)_ , marcando el check en las opciones una vez posicionados en la línea a modificar.

  

Si queremos cambiar el cálculo de una línea debemos seleccionarla y pulsar sobre el texto fórmula que aparece en formato azul. Se desplegará el asistente de la fórmula para poder ditar. Podemos ver en detalle y con descripción las cuentas que forman parte la fórmula del epígrafe.

  

  

![](../../../../docs_assets/images/Cr39SET469_KSquTY_Y_BcFqbDneSnwR6g.png)

_Fórmula de una línea del balance_

  

  

  

Si queremos añadir una nueva cuenta, bien buscándola o bien filtrándola, seleccionamos la cuenta y la agregamos a la fórmula. En caso de querer eliminar alguna cuenta de la formula, seleccionamos la cuenta en el  _grid_ de la formula, y pulsamos “Eliminar”. Paso seguido haremos clic en “Aceptar” para almacenar la fórmula. Si queremos que los cambios se reflejen en el balance, tenemos que pulsar “Guardar” y paso seguido “Actualizar”. De esta forma se almacenan y se visualizan los cambios en el balance.

  

Si observamos las cuentas seleccionadas de la formula, a la derecha veremos dos columnas:

  

1 . - (+) significa que, si seleccionamos la opción, el valor de la cuenta en la formula será en valor absoluto.

2 . - (Saldo) nos permite cambiar el signo del saldo de la cuenta realizando doble clic sobre el signo “+” o “-“.

  

El campo “Si Negativo” es el que debemos rellenar cuando queremos que la formula y la línea que estamos viendo se muestre en otra clave, si el valor del cálculo resultante es negativo.

  

  

![](../../../../docs_assets/images/gnkTo-N7JBTWvNsy-Vg7OhiRJX3GLX0ZYg.png)

_El campo “Si Negativo”_

  

  

Por ejemplo, en el siguiente balance de situación la cuenta 5523 si es positiva la mostraríamos en A24, pero si la 5523 sale en negativo, nos saldría en la clave B48, que es una clave del pasivo (o la que le indiquemos).

  

Con las opciones de la botonera, podremos cambiar de nivel una línea, mover su posición, movernos a siguiente línea, insertar una nueva o eliminar la línea de la posición.

  

![](../../../../docs_assets/images/GbVZOhZGflcPALAADPwBPIY7eOfsbZ91eQ.png)

_Las opciones de la botonera_

  

  

Con el botón “Insertar” añadimos una línea por encima de la línea en la que estamos situados.

Cuando insertamos una línea deberíamos rellenar su descripción, su clave y su fórmula. Tras ello, aceptar, guardar y actualizar el balance. Si insertamos una línea de nivel inferior, para que el epígrafe superior la tenga en cuenta en su fórmula, tendremos que cambiar la fórmula del epígrafe para que considere la nueva línea en su cálculo.

  

  

Si observamos las líneas de un balance, podemos ver que hay ciertos títulos que tienen una fórmula o clave para que la suma posterior de esa información dependa o se asocie a ese epígrafe en concreto. Luego tenemos otros epígrafes que tienen fórmulas más específicas, como, por ejemplo, una fórmula basada en un funcionamiento de grupos de cuentas específicas. Las agrupaciones “1. 2. 3.” normalmente son sumas de las claves que tienen por debajo (a) (b) (c) (d)

  

  

  

![](../../../../docs_assets/images/wjJOrfsconhQKtit-j3NS0inRrcUBUTZaQ.png)

![](../../../../docs_assets/images/pLxfc4g1f836TVBGqM07x02x3KBxkaFKFQ.png)

_Configuración fórmula de las líneas_