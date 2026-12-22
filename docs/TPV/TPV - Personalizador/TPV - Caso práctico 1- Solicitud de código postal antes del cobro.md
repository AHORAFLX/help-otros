# TPV - Caso práctico 1: Solicitud de código postal antes del cobro.

En el primer caso de uso veremos la posibilidad de solicitar un código postal, el país y unas observaciones antes del cobro y el posterior guardado de la información recogida en la tabla temporal de tickets y en la de pedidos.

  

En primer lugar, debemos añadir los campos configurables necesarios para el funcionamiento de la personalización. Para ello iremos al Admon de Ahora-ERP y en en el apartado campos configurables seleccionaremos el objeto Ticket e indicaremos "Conf_Tickets" como valor en el campo Tabla. Posteriormente añadiremos los campos necesarios para la personalización: _Pers_Pais, Pers_CP, Pers_Observaciones._

  

Indicamos los siguientes valores en la configuración de los campos:

  

![](../../docs_assets/images/M76JiSh9b-MwkSeLqnU0Zx83jgCEgIY3Lw.png)

  

Después tendremos que repetir el mismo procedimiento con el objeto Pedido. Añadiremos los campos necesarios: _Pers_Pais, Pers_CP, Pers_Observaciones_ y "Conf_Pedidos_Cli" como valor en el Campo Tabla con la siguiente configuración:

  

![](../../docs_assets/images/HGJj4CP4iwLO7WJorJFUeuwN-iTnf7ae7Q.png)

  

Cuando tengamos configurados todos los campos debemos crear la ventana que solicitará el código postal antes del cobro. Para ello debemos abrir el PersonalizadorAhora-TPV y seleccionar el apartado de Diseñador - > Modelos en el menú superior derecha de la aplicación.

  

Abrimos el desplegable de datos del modelo e introducimos los datos necesarios de la ventana. En este caso introduciremos los siguientes valores.

  * Botón de radio de activación: Activado
  * Tipo: Ventana de petición de datos.
  * Descripción: Solicitud de código postal
  * Descripción extendida: Ventana de solicitud del código postal del cliente antes del cobro.
  * El campo Origen de datos, al no ser necesario para la personalización, lo dejamos en blanco.  
  

![](../../docs_assets/images/hdmvbv8gpfJT5UFViWJ8kSDuU8p85YcBbA.png)

  

  

Posteriormente vamos a configurar los elementos de la pantalla. Abrimos el desplegable de Componentes y añadimos un frame flotante que hará la función de marco principal de la ventana.

  

![](../../docs_assets/images/sm5-SoM_vJzPz0Y165dLdMe2Q-vJtmpH6Q.png)

  
Y nos añadirá el elemento en la parte izquierda de la pantalla en el apartado de visualización.

  

![](../../docs_assets/images/6U6FZ7WXqVsu-CyiziqZwTUuECOUZjjWfw.png)

  

Vamos a indicar que el frame haga un reparto de las secciones verticalmente a lo largo del espacio disponible para que el título se coloque arriba, los campos en el centro y la botonera abajo.

  

Para ello, teniendo seleccionado el Frame desplegamos Diseño- > Distribución y seleccionamos dirección Horizontal y justificado entre:

  

![](../../docs_assets/images/sxSToU0gfMfo_bs6ySRQ2H7C_gmB9c3raA.png)  

  

Después, también en el apartado de Componentes , desplegamos la opción de "Sección" y añadimos 3 secciones que conformarán el cuerpo de la ventana (Podemos editar en el campo _descripción_ en el desplegable de _Parametría_ las descripciones de las secciones, en nuestro caso se llamarán _topBar, midBar y botBar_):

  * La parte superior que contendrá el título de la ventana y un botón de cerrar la propia ventana.
  * La parte media que contendrá los campos a rellenar.
  * La parte inferior que contendrá el botón de guardado de la ventana.

Cuando tengamos las 3 secciones creadas podemos verificar que las secciones están correctamente creadas desplegando la opción Esquema del modelo y comprobando que existen 3 secciones creadas dentro del marco principal. Es importante volver al frame antes de añadir cada sección , para evitar que se creen unas dentro de otras.   
  
![](../../docs_assets/images/PcStOO9dy-NNkNHegAbn3RUH4oF5nAl8Tw.png)

  

Empezamos por la sección superior dando una altura a la sección. Seleccionamos la topBar y abrimos el desplegable de Diseño y el de Tamaño y fuente.

  

![](../../docs_assets/images/6soWeOQY7bccAmPA01wokweSFHgHo6kxew.png)

  

Vamos a indicar que la sección tenga una altura de 50 píxeles y un ancho del 100% de la ventana y con esto tendremos configurado el espacio de la sección superior. También vamos a darle espacio de separación entre el título y el botón de cerrar ventana: desplegamos Diseño - > Distribución y en Justificado seleccionamos la opción Entre :

  

![](../../docs_assets/images/ywN6yE6X1mPTQCT3w00rmWzqB06hm5OPmQ.png)  

  

  

Pasamos ahora a crear un título y un botón para cerrar la ventana en la sección superior. En primer lugar seleccionamos la topBar haciendo click sobre la sección correspondiente en el panel de visualización izquierdo o haciendo click sobre el nodo de la _topBar_ en el Esquema del modelo _._ Seleccionada la sección, abrimos el desplegable de Componentes - > componente para seleccionar un título:

![](../../docs_assets/images/oQ5kUHL48PGXp2PII8Gq4bCj9EkzPWYfSg.png)

  

  

Una vez añadido nos aparecerá en el panel izquierdo:

  

![](../../docs_assets/images/R6ZU7PneM_ceBQ4_FT6M_qgkas5l1MwrGg.png)

  

Posteriormente vamos a editar el tamaño del título abriendo el desplegable de Diseño - > Tamaño y fuente  y le indicaremos que tiene un alto y ancho del 100%:

  

![](../../docs_assets/images/oyZ9gkDqDUyeJjXBirQ4saCdDGIsMzudXg.png)  

  

También vamos a indicar el valor del título desplegando Parametría y escribiendo en el campo valor Solicitud de código postal:![](../../docs_assets/images/fQvL_9wj7Bb3TJ9Pj61uTT9wgv5apKSIdw.png)

  

Vamos a dotar al título de un color de fondo desplegandoDiseño - > Tamaño y fuente y seleccionando la opción de Fuente & Fondo. Para mantener la línea de colores, la fuente será de color blanco y el fondo uno de los azules predeterminados #26517e

  

![](../../docs_assets/images/J08CS9R4joGdpaeIOsVDWAYjwpNmWx-OEA.png)

Después de añadir el título vamos a añadir el botón de cerrar la ventana. Para insertarlo, debemos volver a seleccionar la sección y, a continuación, abrir el desplegable de Componentes - > componente y seleccionar un Ahora menú. Para comprobar que se ha añadido correctamente vamos a darle un tamaño abriendo el desplegable Diseño - > Tamaño y fuente e indicando valores de 50 píxeles en el ancho y el alto. 

  

![](../../docs_assets/images/zbCFKMDxmai_mYfDe-kAdCk1DiHGEHi5-A.png)

  

Podemos ver que ahora hay un cuadrado bordeado que es la representación del menú en la esquina opuesta al título:

  

  

![](../../docs_assets/images/GCoQe8y_5Ke9FUja1_ou1KblIm7u3Y5hkA.PNG)

  

Para configurar los datos/parámetros del menú abrimos el desplegable Parametría e indicamos la siguiente configuración:

  

![](../../docs_assets/images/TxTvs8ajUY2B3TT0moGloU8fYg6KVIS2bw.png)

  

  

  

Hay que prestar atención al campo Menú que es el campo que hará referencia al menú seleccionado. Debemos desplegar la lista y seleccionar el deseado, según haga referencia al pie de página, línea... En este caso necesitamos el Menú estándar de cerrar una ventana que está clasificado dentro de Formulario.

  

![](../../docs_assets/images/G1W_FNF4a6ijVp0p8OV2MZoOXCxoC37IXQ.png)

  

  

Con esta configuración ya tendremos lista la sección superior de la ventana y quedaría un aspecto similar a : 

  

![](../../docs_assets/images/iMoV36k0ZV7WOis80V7sUlnQlGzh8QDaGg.PNG)

  

Pasamos a la sección que contendrá los campos necesarios para la personalización: Desplegable países, código postal y observaciones.

  

Abrimos el esquema del modelo y seleccionamos la segunda sección:

  

![](../../docs_assets/images/CkQbuypFttN4BkXZW2qvBQ-1nvsxwkAuqw.png)  

  

  

Después desplegamos Componentes - > Componentes y seleccionamos Desplegable con filtro:

  

![](../../docs_assets/images/WsB74Z09FUcxR1dHRClxhzkjWlGzTQfs2A.png)

Abrimos Parametría e indicamos los siguientes valores:

  * Check Requerido marcado
  * Descripción : Desplegable países.
  * Name: Nombre que hemos indicado en la definición de los campos al inicio de la personalización, en este caso Pers_Pais
  * Valor: como queremos que españa sea el páis por defecto le indicaremos ES como valor
  * Label: Países
  * Origen de datos: tabla o vista de donde obtendremos la información: Geo_Paises
  * Filtro: vacío
  * Campos: IdPais,Pais. Sin las comillas dobles.

![](../../docs_assets/images/moP-TM7EiacqpO1jBWt4ktR3gGHxAFyCUw.png)

  

Pasamos a añadir el campo deCódigo Postal: volvemos a seleccionar la sección y desplegamos Componentes - > Componente y seleccionamos Input:

  

![](../../docs_assets/images/90W5PLO3SIHJEeV2ja2yw040DLNve6pB_g.png)

  

Después desplegamos Parametría e indicamos los siguientes valores:

  * Check Requerido activado
  * Descripción: Input código postal
  * Name: Pers_CP(El nombre que le habíamos dado al campo en definición previa)
  * Valor: vacío (no queremos ninguno preseleccionado)
  * Label C.Postal
  * Tipo: Texto

![](../../docs_assets/images/NJ0BYEsIM04017bV30IX5Sn0L2q2okVPyQ.png)

  
Por último, vamos a añadir el campo restante de Observaciones: seleccionamos la sección de nuevo y volvemos a añadir un input como hemos hecho con el Código postal. En el apartado Diseño > Tamaño y fuente, le asignamos una anchura de 600px. Después vamos a editar su Parametría con los siguientes valores:

  * Check Requerido No activado
  * Descripción: Input observaciones  

  * Name: Pers_Observaciones
  * valor: vacío
  * Label : Observaciones
  * Tipo: Texto

![](../../docs_assets/images/DmAqRua4C9UfzmQ9CQxmzi1gfqauLDpGdQ.png)

  

Con los 3 campos creados debería quedar una disposición tal que así:

  

![](../../docs_assets/images/sywBC5bZ33lInnhPNNsvPD3oQLjZiSWjjw.png)  

  

Antes de continuar, vamos a guardar el modelo, pues el paso siguiente implica cambiar de ventana.

  

Para finalizar la ventana necesitamos un botón de guardado y uno de cancelar la ventana. Para ello vamos a crear un nuevo Menú que contenga los botones. El proceso de Cancelar viene definido de forma estándar pero sí debemos crear un proceso de guardado del formulario personalizado. Primeramente necesitamos crear un Subproceso con las siguientes opciones:![](../../docs_assets/images/r5sFNFFsCJkgzUIKpr0yK5x3tgKSCRi-cg.png)

  

  * Tipo:Guardado de formulario.
  * Descripción: Guardar código postal
  * Descripción extendida: Subproceso que guarda el código postal
  * Función post ejecución: seleccionar de la listamodelosCerrarContinuar y dejar los parámetros que vienen por defecto

![](../../docs_assets/images/Fbk7_xD1DjQBMysfcL-ff5vWI3Csff3bkQ.png)

  

  * Origen de datos: Será necesario crearlo (Más abajo tendremos el código de creación del procedimiento "pPers_GuardaCPTicketVenta " ):  

![](../../docs_assets/images/L5w7_Q179AZ6hwvliy4Y-lhn5nn9-N7GqQ.png)

  

  * Parámetros: Hará falta añadir el parámetroIdTicketya que es esperado por el procedimiento: pulsamos el botón "añadir propiedad ".

  
![](../../docs_assets/images/5Ee_BOySJL70i0nwbNUJaTj19glPi2G9ag.PNG)  
  
Esto nos creará elparámetro correspondiente y lo podremos configurar para que la propiedad sea "IdTicket " y el valor "@Ticket.IdTicket ". A partir de la versión 4.4.2400.52 , el valor será "{{Ticket.IdTicket}} ".

  
![](../../docs_assets/images/dwFUfwsocoiKhniTGwdbsRXOSa_InOtpNQ.png)

  

Ahora necesitamos crear unProceso para asignarle el Subproceso que acabamos de crear. Para ello abrimos la opción de Procesos en el menú superior derecha y creamos un proceso con las siguientes características:

  

  * Área: Formulario
  * Descripción: Guardar CP
  * Etiqueta: Guardar CP
  * Refresca: "NADA"
  * Activado: Activado
  * Ayuda: Proceso que guarda el código postal
  * Icono: pulsar con el botón segundario del ratón y asignar el icono deseado En el ejemplo vamos a usar solo texto, por lo que no influye.

  

Ahora vamos a asignar el subproceso al proceso abriendo el desplegable Guardado de formularios en el panel lateral derecho(El área donde creamos el subproceso) y arrastramos al cuadro de Componentes del proceso el subproceso Guardar código postal:![](../../docs_assets/images/4Dnp-zJ9OdibkypfDOOa2twy9O9YaK_uPw.png)

  

Tras guardar el proceso, únicamente falta crear unMenú que contenga los procesos de guardado y cancelación de la ventana. Abrimos el desplegable superior derecha y seleccionamos la opción de Menú con las siguientes opciones:![](../../docs_assets/images/fXFpiyZJlzq_p7d3YCZUq3MZDz0fE9SHfQ.png)  

  * Área:Formulario
  * Descripción: Botonera ventana petición código postal. Este será el nombre que seleccionaremos posteriormente en el modelo.
  * Ayuda: Descripción que queramos del menú
  * Activado: Activado

Ahora vamos a asignar los procesos de Guardar y Cancelar. Para el de guardar debemos abrir el desplegable Formulario y el proceso Guardar del panel de la derecha y arrastrarlo a Componentes del menú. Para el de Cancelar haríamos lo mismo pero con el proceso de Cancelar situado en la misma área que el de guardar.![](../../docs_assets/images/a867fma9Mc3cLk0LlK6XMHjG0OAxUUBD3w.png)  

  

Cuando ya tengamos el menú configurado pulsamos guardar y podemos continuar con el modelo.

  

Volviendo a la creación de la ventana, seleccionamos la tercera sección en el esquema del modelo y en el desplegable de Diseño - > Tamaño y fuente indicamos que tenga 100% de ancho y 60 px de alto.![](../../docs_assets/images/_iDaS-nCV-FQMldpoEBw25MZFgnYr76W3g.png)

  

Con el estilo de la sección definido vamos a abrir el desplegable deComponentes - > Componente y seleccionamos un Ahora menú el cual le indicaremos en Diseño - > Tamaño y fuente  un 100% de alto y un 100% de ancho para que ocupe el mismo espacio que el componente de la sección.

  

![](../../docs_assets/images/uwYn1P9Bv2hT--Dr394HSj6s-N6WBfcIKw.png)

  

  

Definido el estilo del menú, vamos a pasar a definir la Parametría con estas opciones:

  

  * Descripción: Botonera inferior
  * Name: BotoneraInferior
  * Menú: Aquí seleccionamos el menú que acabamos de crear, dentro de la sección Formulario.
  * Alineación: seleccionamos centro para que los botones queden alineados en el centro del menú
  * Tipo: Solo texto

  

![](../../docs_assets/images/qoip84dJ4t0S2LF46_JxtAf5wW_C5fMoOw.png)

  

  

Con esto ya tendríamos finalizada la creación del Modelo o ventana de la solicitud de código postal y ahora debemos asignar esta nueva ventana a la acción previa del cobro.

  

Para ello necesitamos crear un Subproceso que contenga la ventana que hemos creado.

  

En la edición de subprocesos creamos uno con las siguientes opciones:

  

  * Tipo: Modelo (hace referencia a los modelos personalizados)
  * Descripción: Proceso de petición de código postal pre cobro
  * Descripción extendida: Proceso de petición de código postal pre cobro
  * Modelo: seleccionar de la lista el modelo recién creado, 'Solicitud de código postal '.

  

Guardamos el subproceso y pasamos a la edición de procesos para crear un proceso que contenga el subproceso de la vista que acabamos de crear. Para ello, seleccionaremos el proceso estándar Pre-ejecución > Antes del cobro

  

Descripción: Antes del cobro con CP

Marcar Activado

Y en componentes del procesoasignamos el subproceso de la ventana que hemos creado arrastrándolo al cuadro.

  

![](../../docs_assets/images/3UKQWRVWXC9QcmxX0BItUdIcQfRvEj6v9w.png)  

Después de guardar el Proceso nos quedaría algo así:

  

![](../../docs_assets/images/MYuWKBuFZddo8H3bASVNCN1ku90osQfRyg.png)

Con esto, ya tendríamos asociada la ventana al proceso de antes del cobro.

  

Antes de visualizar esta ventana, vamos a darle un poco de estilo:

  

Al botón de cerrar le cambiamos el color de fuente a blanco , y el color de fondo al mismo que tenga el título, en este caso, #26517e.

  

![](../../docs_assets/images/ggJnISdkGRu0T5-kv1ZSCNJKrvfa_giJUw.png)

  

Vamos a seleccionar el frame flotante , y en el apartado de Diseño - > Tamaño y fuente le vamos a dar un 50% de ancho y un 0% de alto (automático).

  

![](../../docs_assets/images/-zglCv7frjyQa9g9Nt-w-j29onUi_-MDug.png)

  

Ahora, vamos a ponerle un poco de relleno a la sección midBar. Se puede aplicar un relleno general, que colocaría en todos los lados, pero en este caso, vamos a poner 0,5rem más en la parte de abajo.

  

![](../../docs_assets/images/FhoQocZ4iNjfkwT8pf2ZTlTZmuCUZ5jf9g.png)

  

Al selector de país y el input de C. Postal , les vamos a poner un 45% de ancho y 50px de alto.

  

![](../../docs_assets/images/66Sph3jum-gX0JeD_rXsWHmqNx9JNVvCTQ.png)

  

Y finalmente, al input de observaciones , un 90% de ancho y 50px de alto.

  

![](../../docs_assets/images/T64WCa-TMzVuQVB4yejN2kCvVXrF7OVODw.png)

  

Para poder probar esta nueva funcionalidad será necesario salir de Ahora TPV y volver a entrar. Según la configuración de pantalla y si se han seguido o no todos los pasos de Diseño, obtendremos una ventana similar a la siguiente:

  

![](../../docs_assets/images/Hq33aGsoswDYfRBg_YBkqnme-A6XlZxsyg.png)

  

 *

  

Cuando tengamos creada la ventana creada y estructurada a nivel de relaciones de procesos y subprocesos, necesitamos crear un procedimiento almacenado en la base de datos que se encargue de recoger los nuevos campos y los inserte en la tabla de tickets correspondiente: utilizaremos el nombre procedure que le hemos indicado al subproceso de guardar creado previamentepPers_GuardaCPTicketVenta

  

  

    
    
```vb
IF OBJECT_ID('pPers_GuardaCPTicketVenta', 'P') IS NOT NULL
```
      DROP PROCEDURE pPers_GuardaCPTicketVenta
    GO
    

```sql
CREATE PROCEDURE [dbo].[pPers_GuardaCPTicketVenta]
      @iXML xml,
      @oXML xml OUTPUT
    AS
    
    DECLARE @VRET INT
    
    BEGIN TRY
      
      DECLARE @IdTicket int
      DECLARE @Pais varchar(2)
      DECLARE @CP varchar(20)
      DECLARE @Observaciones varchar(500)
    
      SELECT @iXML =CAST(REPLACE(REPLACE(REPLACE(CAST(@iXML AS VARCHAR(MAX)), '"', ''), '&lt;', '<'), '&gt;', '>') AS XML)
    
      BEGIN TRAN
    
      SELECT 
        @IdTicket = T.C.value('IdTicket[1]', 'varchar(50)'),
        @Pais = T.C.value('Pers_Pais[1]', 'varchar(2)'),
        @CP = T.C.value('Pers_CP[1]', 'varchar(20)'),
        @Observaciones = T.C.value('Pers_Observaciones[1]', 'varchar(500)')
      FROM @iXML.nodes('./data') T(C)
    
      IF ISNULL(@Pais, '') = '' SET @Pais = 'ES'
    
      UPDATE Conf_Tickets SET 
        Pers_Pais = @Pais,
        Pers_CP = @CP,
        Pers_Observaciones = @Observaciones
      WHERE IdTicket = @IdTicket
    
      SET @oXML = 
        (SELECT
          (SELECT 
            'ok' AS Estado
            --,'Resultado: ' + CONVERT(varchar(50), @IdTicket) + ' ' + ISNULL(@Pais,'NADA') + ' ' + ISNULL(@CP,'NADA') + ' ' + ISNULL(@Observaciones,'NADA') as Mensaje
            , 'Resultado: Datos adicionales de ticket guardado correctamente'
          FOR XML PATH('Respuesta'), ELEMENTS, TYPE),
          (SELECT  
            'Datos adicionales de ticket guardado correctamente'
            --@IdTicket as IdTicket, @Pais as Pers_Pais, @CP as Pers_CP, @Observaciones as Pers_Observaciones
          FOR XML PATH('data'), ELEMENTS, TYPE),
          (SELECT  
            NULL
          FOR XML PATH('view'), ELEMENTS, TYPE)
        FOR XML PATH('Resultado'), ELEMENTS, TYPE)
    
      COMMIT TRAN
    
      RETURN -1
    
    END TRY     
    
    BEGIN CATCH
      IF @@TRANCOUNT>0 ROLLBACK TRAN
    
      DECLARE @CatchError NVARCHAR(MAX)  
      SET @CatchError = CASE WHEN ERROR_NUMBER()=3609 OR ERROR_NUMBER()=266 THEN '' ELSE dbo.funImprimeError(ERROR_MESSAGE(), ERROR_NUMBER(), ERROR_PROCEDURE(), @@PROCID, ERROR_LINE()) END
    
      SET @oXML = 
        (SELECT
          (SELECT 
            'error' As Estado,
            @CatchError as Mensaje
          FOR XML PATH('Respuesta'), ELEMENTS, TYPE),
          (SELECT        
            NULL
          FOR XML PATH('data'), ELEMENTS, TYPE),
          (SELECT  
            NULL
          FOR XML PATH('view'), ELEMENTS, TYPE)
        FOR XML PATH('Resultado'), ELEMENTS, TYPE)
      RETURN -1
    END CATCH
    GO
    
    zpermisos 'pPers_GuardaCPTicketVenta'
    GO
    
    ----------------------------------------------------------------------------------------------------------------------------------------------------------
    ----------------------------------------------------------------------------------------------------------------------------------------------------------
    ----------------------------------------------------------------------------------------------------------------------------------------------------------
    ----------------------------------------------------------------------------------------------------------------------------------------------------------
    ----------------------------------------------------------------------------------------------------------------------------------------------------------
    
    
    DELETE FROM API_EXEC WHERE ProcName = 'pPers_GuardaCPTicketVenta'
    GO
    INSERT INTO API_EXEC (ProcName)
      SELECT 'pPers_GuardaCPTicketVenta'
    GO
    DELETE FROM API_List_Column WHERE ObjectName = 'Geo_Paises' AND (ObjectColumn = 'IdPais' OR ObjectColumn = 'Pais')
    GO
    DELETE FROM API_List WHERE ObjectName = 'Geo_Paises'
    GO
    
    INSERT INTO API_List (ObjectName, FilterRequired)
      VALUES ('Geo_Paises', 0)
    GO
    
    INSERT INTO API_List_Column (ObjectName, ObjectColumn)
      VALUES  ('Geo_Paises', 'IdPais')
          ,('Geo_Paises', 'Pais')
    GO
```

Por último, necesitamos un procedimiento post necesario para insertar los datos temporales del ticket en el pedido:

  

    
    

```sql
ALTER PROCEDURE [dbo].[TPV_Genera_Documentos_Desde_Ticket_Personalizado_Post]
      @IdTicket T_Id_Pedido,
      @IdApertura int,
      @IdAlbaran T_Id_Albaran,
      @IdContrato int,
      @NoGeneraMov bit
    AS
    -- =============================================
    -- #AUTOR:
    --        CEESI
    -- #NAME:
    --        TPV_Genera_Documentos_Desde_Ticket_Personalizado_Post
    -- #CREATION:
    --        04/05/2020
    -- #CLASIFICATION:
    --        002-GESTION COMPRAS y VENTAS
    -- #DESCRIPTION:
    --        Personalizado post de TPV_Genera_Documentos_Desde_Ticket
    -- #PARAMETERS:
    --        @IdTicket:
    --        @IdApertura:
    --        @IdAlbaran:
    --        @IdContrato:
    --        @NoGeneraMov:
    -- #OBSERVATIONS:
    --        
    -- #CHANGES:
    --
    -- #EXAMPLE:
    --        
    -- =============================================
    BEGIN TRY
    
      DECLARE @IdPedido as T_Id_Pedido
      DECLARE @Pais varchar(2)
      DECLARE @CP varchar(20)
      DECLARE @Observaciones varchar(500)
    
      IF NOT ISNULL(@IdTicket, 0) = 0 BEGIN
    
        SELECT 
          @Pais = Pers_Pais,
          @CP = Pers_CP,
          @Observaciones = Pers_Observaciones
        FROM Conf_Tickets 
        WHERE IdTicket = @IdTicket
    
        -- Obtenemos el IdPedido a modificar
        SELECT @IdPedido = IdPedido FROM Pedidos_Cli_Lineas WHERE IdAlbaran = @IdAlbaran
    
        IF ISNULL(@IdPedido, 0) <> 0 BEGIN
          UPDATE Conf_Pedidos_Cli SET 
            Pers_Pais = @Pais,
            Pers_CP = @CP,
            Pers_Observaciones = @Observaciones
          WHERE IdPedido = @IdPedido
    
        END
        --FROM Albaranes_Cli_Cab WHERE IdAlbaran = @IdAlbaran 
      END
    
      RETURN -1
    
    END TRY
    
    BEGIN CATCH
      IF @@TRANCOUNT >0 BEGIN
        ROLLBACK TRAN 
      END
    
      DECLARE @CatchError NVARCHAR(MAX)
      SET @CatchError=dbo.funImprimeError(ERROR_MESSAGE(),ERROR_NUMBER(),ERROR_PROCEDURE(),@@PROCID ,ERROR_LINE())
      RAISERROR(@CatchError,12,1)
    
      RETURN 0
    
    END CATCH
```