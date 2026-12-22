# TPV Offline - Envío de email

A partir de la versión 4.4.2200 Hotfix 32 se incluye una nueva funcionalidad en la gestión de los mensajes de comunicación de la TPV Offline : el envío de emails desde SQL Server con un resumen de los posibles errores en los mensajes entre Central y las Tiendas.

  

Puesto que esta nueva opción requiere de una preconfiguración de SQL Server para poder enviar emails, no se activa por defecto. En este documento se detallan los pasos a seguir para poder activar el envío de emails.

  

#### Configurar SQL Server

  

El primer paso es llevar a cabo la configuración del envío de emails desde SQL Server, para ello será necesario disponer de los datos de un servidor SMTP , así como un usuario y contraseña con permisos de envío sobre el mismo. Puesto que esto escapa del alcance del presente documento, entremos directamente en los pasos a seguir en SQL Server.

  

Desde una ventana del SQL Server Management Studio (SSMS), y con un usuario con permisos de administración (sa), ejecutaremos la siguiente secuencia de comandos:

  

  * Activación del envío de emails desde SQL Server.

    
    
    sp_configure 'show advanced options', 1;
    GO
    RECONFIGURE;
    GO
    sp_configure 'Database Mail XPs', 1;
    GO
    RECONFIGURE
    GO
     

  

  * Creación de un perfil para envío de emails.

    
    
    EXECUTE msdb.dbo.sysmail_add_profile_sp
    @profile_name = 'PerfilComunicaciones',
    @description = 'Perfil para gestionar las notificaciones' ;

  

  * Creación de una cuenta. En este apartado es necesario modificar los valores por los datos reales de emails, servidor smtp y cuenta de acceso a la misma.

    
    
    EXECUTE msdb.dbo.sysmail_add_account_sp
    @account_name = 'EmailComunicaciones',
    @description = 'Email de notificaciones de comunicación',
    @email_address = 'DireccionEmail,
    @replyto_address = 'DireccionReply',
    @display_name = 'Mensajes comunicación',
    @mailserver_name = 'ServidorSMTP',
    @username = 'UsuarioSMTP',
    @password = 'PasswordSMTP';

  

  * Vincular cuentas y perfiles.

    
    
    EXECUTE msdb.dbo.sysmail_add_profileaccount_sp
    @profile_name = 'PerfilComunicaciones',
    @account_name = 'EmailComunicaciones',
    @sequence_number =1 ;

  

  * Asignar el perfil principal

    
    
    EXECUTE msdb.dbo.sysmail_add_principalprofile_sp
    @profile_name = 'PerfilComunicaciones',
    @principal_id = 0,
    @is_default = 1 ;

  

Una vez ejecutado todo lo anterior podemos comprobar que está todo correcto ejecutando el envío de un email de pruebas.

  

    
    

```sql
EXEC msdb.dbo.sp_send_dbmail @recipients='email@email.es',
    @subject = 'Prueba de correo',
    @body = 'Cuerpo del correo',
    @body_format = 'HTML' ;

  

#### Configuración de las notificaciones en mensajes
```

Tras configurar SQL Server se procederá a la configuración y activación manual de la tarea de AHORA Servicio encargada de leer, procesar y enviar los errores generados por los diferentes mensajes que intervienen en el proceso de comunicación.

  

Puesto que todavía no tenemos una interfaz de configuración de los envíos por email todo el proceso de configuración y activación debe de llevarse a cabo por base de datos, si bien este proceso sólo habrá que llevarlo a cabo una única vez.

  

Lo primero a tener en cuenta es que todos los mensajes (tabla Mensajes_Tipos), tienen un campo IdTipoNotificacion que por defecto está a NULL, y que debe coincidir con el registro que se introduzca en la tabla Mensajes_Tipos_Notificacion , tabla encargada de especificar los destinatarios de los emails.

  

Por tanto, el primer paso es realizar una o varias inserciones en esta tabla Mensajes_Tipos_Notificacion. Si se quisiera repartir diferentes mensajes a diferentes destinatarios (Por ejemplo, los mensajes de artículos a los encargados de compras), se podría crear un tipo de notificación diferente por cada grupo de mensajes.

  

  

    
    

```sql
INSERT INTO Mensajes_Tipos_Notificacion (IdTipoNotificacion, Descripcion, Destinatarios, CC, CCO, Desde, Mail_Profile_id)
    VALUES (1, 'Notificación de mensajes de error', 'destinatario@email.es', NULL, NULL, 'comunicaciones@email.es', 1)

  

De la anterior consulta cabe destacar:

  * Destinatarios: email o lista de emails separadas por ";". Son las direcciones a las que se enviará el email.
  * CC: email o lista de emails separadas por ";". Son las direcciones que se incluirán como copia.
  * CCO: email o lista de emails separadas por ";". Son las direcciones que se incluirán como copia oculta.
  * Desde: correo que aparecerá como FROM en el email enviado.
  * Mail_Profile_Id: es el identificador del perfil creado en el paso de configuración de SQL y que se puede consultar con la siguiente instrucción:

    
    
    SELECT * FROM msdb.dbo.sysmail_profile
```

Una vez creado el tipo de notificación , es necesario actualizar los mensajes con el identificador de dicha tabla. Puede asignarse a un subconjunto de los mismos o a todos en general.

  

    
    
    --Asignación del tipo de notificación a todos los mensajes de comunicación

```sql
UPDATE Mensajes_Tipos SET IdTipoNotificacion = 1 

  

#### Activación de la tarea de AHORA Servicio
```

El último paso del proceso es la activación de la tarea de AHORA Servicio que habilita la ejecución del proceso que envía los emails. Esta tarea, por defecto, está programada para ejecutarse durante todo el día, los siete días de la semana, cada media hora.

  

Para activarla simplemente hay que ejecutar el siguiente comando:

  

    
    

```sql
UPDATE ServicioTarea SET Activo = 1 WHERE IdTarea = 8
```