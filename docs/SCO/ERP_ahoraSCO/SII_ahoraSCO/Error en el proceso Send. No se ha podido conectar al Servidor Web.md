# Error en el proceso Send. No se ha podido conectar al Servidor Web

Este mensaje de error se produce por que el servidor del cliente no es capaz de conectarse a nuestra api '[https://siiapi11.ahora.es](https://siiapi11.ahora.es/)'.

  

![](../../../docs_assets/images/r9fv_VA0K5DxoREln2KALQ1XWLMttcIDWQ.png)

Este caso puede deberse a alguna de las siguientes circunstancias:

  

\- Revisar que el campo 'Url' de la tabla 'SII_1_1_Empresas' esté bien configurado, que no tenga espacios o valores innecesarios.

\- El servidor tiene algún tipo de firewall o antivirus que está bloqueando las conexiones a nuestra api.

\- En el servidor, al acceder a la api mediante el navegador 'Internet Explorer', podemos verificar si reconoce como seguro el certificado digital de *.ahora.es.