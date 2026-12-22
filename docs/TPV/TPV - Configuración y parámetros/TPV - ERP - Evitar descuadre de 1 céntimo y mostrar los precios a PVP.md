# TPV - ERP - Evitar descuadre de 1 céntimo y mostrar los precios a PVP

Con el objetivo de evitar la duda del descuadre de un céntimo y saber configurar la TPV para que trabaje a PVP, se ha creado este artículo, donde se explica en un paso a paso sencillo a través de sencillas explicaciones y capturas el proceso de configuración previo.

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 6.8322%;"><img class="fr-fil fr-dib" data-attachment="[object Object]" data-id="2043072747482" src="../../../docs_assets/images/wrNER9h41-zOSbROMC3kEsjjsrvs8w94YQ.png" style="width: 35px;"/></td><td style="width: 93.0411%;"><span style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-weight: 400; text-align: start; text-indent: 0px;'>Se debe activar el parámetro </span><span style='box-sizing: border-box; word-break: break-word; overflow-wrap: break-word; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-weight: 400; text-align: start; text-indent: 0px; color: rgb(24, 50, 71);'>TPV_PRECIOS_CON_IVA</span><span style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-weight: 400; text-align: start; text-indent: 0px;'>  requerido.</span></td></tr></tbody></table>

 

 * NOTA: Si quieres saber como realizar la configuración a PVP y activar el parámetro puedes consultar el [siguiente artículo.](TPV%20-%20Parámetros%20-%20Mostrar%20precios%20a%20PVP.md)

 *

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 8.5052%; vertical-align: top;"><img class="fr-fil fr-dib" data-attachment="[object Object]" data-id="2043072779203" src="../../../docs_assets/images/LmzSbU-EiYVu1-gLU7fZ4XxnOmiau7eApA.png" style="width: 35px;"/></td><td style="width: 91.3681%;"><div dir="ltr"><br/></div><div dir="ltr">En la lista de precios, seleccionar el número de decimales para trabajar a mas de 4 decimales para evitar el descuadre de un céntimo.</div><p><br/></p><p>La tarifa debe estar marcada para trabajar a PVP, a continuación pulsar guardar.</p><br/>El parámetro de TPV <span style="color: rgb(29, 28, 29); font-family: Slack-Lato, appleLogo, sans-serif; font-size: 15px; font-style: normal; font-variant-ligatures: common-ligatures; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; background-color: rgb(248, 248, 248); text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;">TPV_DECIMALES_PRECIO </span>  también debe estar configurado a mas de 4 decimales.</td></tr></tbody></table>

 

  

![](../../docs_assets/images/iblHKohvFeYor5hLIMyTAI-ATuMgAtY60A.png)

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 8.1115%;"><img class="fr-fil fr-dib" data-attachment="[object Object]" data-id="2043072781237" src="../../../docs_assets/images/ZkOEPQChLAgJv9awY6pUDzQq0-qO5gDwug.png" style="width: 35px;"/></td><td style="width: 91.7617%; vertical-align: top;"><br/>El objeto caja de estar configurado con  la tarifa que se haya marcado con PVP.</td></tr></tbody></table>

 

  

![](../../docs_assets/images/jnP63PqEtffZD133ls4X_itIGHiTcI_MZQ.png)

  

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td style="width: 8.6446%;"><img class="fr-fil fr-dib" data-attachment="[object Object]" data-id="2043072781519" src="../../../docs_assets/images/GD3nz_CKpKMacCU7D6i_7mVdXZhb_44zBg.png" style="width: 35px;"/></td><td style="width: 91.3554%;">Por último, en el cliente CONTADO que se ha asignado a la caja se debe establecer el método de precio</td></tr></tbody></table>

 

  

![](../../docs_assets/images/attachment.png)

  

Con todos estos pasos completados, ya no se visualizará descuadre de un céntimo y los importes a PVP de la línea coincidirán con el total.