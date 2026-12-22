# 0 -Pasos para mandar el mail de versiones

1. A primera hora, recordar a los compis que metan las notas de la versión.
  2. Revisar notas de la versión: con las issues del changelog, comprobar que están todas. 
     * Si falta alguna, se le pide a quién la cerró que la documente. 
     * Si está de vacaciones, intenta documentarla tú. 
     * Si la ha cerrado integrador, no tiene nombre o es de un programador, documéntala tú
  3. Compilar docuy revisar la documentación en Freshdesk:
     * Limpiar notas de la versión: eliminar las secciones sin entradas
     * Actualizar y publicar los siguientes artículos, si procede:
       * Registro de cambios de bbdd:
       * Novedades TPV:
       * Resumen de novedades:
       * Novedades:
  4. Crear versiones para seleccionar en los tickets
  5. Subir archivos a wetransfer
  6. Añadir la descarga en el portal
  7. Modificar el canva
  8. Modificar el mailchimp
  9. Enviar mailchimp de prueba a tu correo para comprobar que está todo bien
  10. Si está todo bien, reenviar el mail del punto 9 a ceesiall
  11. Subir [nugget](http://teamcity:8111/viewType.html?buildTypeId=Modulos_AhoraInstall50_Nuget) (ver más abajo)
  12. ~~Cambiar[vacía](http://mi.ahora.es:8111/viewType.html?buildTypeId=Erp_ErpNetInstalador&branch_Erp=5.0.0&tab=buildTypeStatusDiv) del migrador \\\srvmigradornew\resources\erpvacia4to5 ~~ \-- AHORA SE SUBE CON EL NUGET
  13. Descargar el traductor (fichero zip) de la [rama del hotfix correspondiente](http://mi.ahora.es:8111/viewType.html?buildTypeId=Erp_ErpNetInstalador&tab=buildTypeStatusDiv&branch_Erp=5.0.0) (solamente si hay cambios , igual 14 y 15)
  14. Subir enlace descarga (wetransfer) del traductor al [portal](https://sc.ahora.es/Index#eyJuYXZpZ2F0ZUZ1biI6Im9wZW5wYWdlbmFtZSIsInRhcmdldGlkIjoibWFpbiIsIm9iamVjdG5hbWUiOiJQQ19Eb3dubG9hZCIsIm9iamVjdHdoZXJlIjoiKERvd25sb2FkSWQ9MjUzOSkiLCJwYWdlbmFtZSI6IlBDX0Rvd25sb2Fkc19FZGl0IiwidXNlcmlkIjoiNmVjN2RiNTYtZGY0ZC00Mjg0LTg1MTUtOTEzMTQzMGYxNjgyIiwicGFnZXR5cGVpZCI6InZpZXciLCJvcGVuZXIiOiJyZWFsTWFpbiIsImRlc2NyaXB0aW9uIjoiRGVzY2FyZ2FzIn0=)
  15. Dejar el traductor en la carpeta \\\srvmigradornew\resources\Traductor
  16. Enviar el mailchimp

  

Revisar también los puntos de <http://cc.ahora.es/erp/estandar/-/wikis/Pasos-para-sacar-versi%C3%B3n>

  

.- Subir [nugget](http://teamcity:8111/viewType.html?buildTypeId=Modulos_AhoraInstall50_Nuget) aplicando estos pasos:

  

![](../../../../docs_assets/images/emTNRLv1ck0P7XaoXTLD5ENAi7fPlnJeEg.png)

![](../../../../docs_assets/images/fyjHUcLTgzr_bN9PeK85Zsc4fqXdFqOuCw.png)

Para comprobar que se ha subido, se puede consultar aqui: [](https://nuget.ahorabh.com/)[Packages - BaGet](https://nuget.ahorabh.com/) y [AhoraERP.EXE 5.0.0.58 - BaGet](https://nuget.ahorabh.com/packages/ahoraerp.exe)