# TPV - Configurar Documentos

Desde la versión 4.4.2400.24 se integra una solución para diseñar documentos en formato ticket. Esta nueva herramienta es el "Diseñador de documentos" y se encuentra dentro del personalizador de AHORA TPV. 

  

![](../../docs_assets/images/q6rJbE-E7TkGDj9F89HiodKNaNYgNm-bAQ.png)  

Con el diseñador también se incorporan nuevos conceptos y funcionalidades importantes para desarrollar modelos (no solo documentos) como son los [Orígenes de datos](../TPV%20-%20Personalizador/TPV%20-%20Orígenes%20de%20datos.md) y las[Condiciones](../TPV%20-%20Personalizador/TPV%20-%20Condiciones.md).

  

Para conocer en detalle estas nuevas funcionalidades consulta los artículos:

  * [TPV - Editor y diseñador de documentos (modelos imprimibles)](../TPV%20-%20Personalizador/TPV%20-%20Editor%20y%20diseñador%20de%20documentos%20(modelos%20imprimibles).md).md).md).md).md).md).md).md).md)
  * [TPV - Orígenes de datos](../TPV%20-%20Personalizador/TPV%20-%20Orígenes%20de%20datos.md) 
  * [TPV - Condiciones](../TPV%20-%20Personalizador/TPV%20-%20Condiciones.md).IMPORTANTE
    El documento originado con el diseñador se va gestionar como cualquier otro modelo. La única diferencia entre un modelo y un documento es que este último va a ser imprimible

  

Si desplegamos los modelos disponibles, actualmente podemos encontrar la factura simplificada dentro de los modelos estándar, esta puede ser utilizada como modelo base para personalizarla al igual que muchos modelos de la aplicación.

  

![](../../docs_assets/images/eSWAIQ2gVKR7ywwK_m3adB2JaTPzcuv--Q.png)

  

  

Este es el aspecto que presenta el modelo para la impresión de factura simplificada.

  

![](../../docs_assets/images/ZPbL-DmUGS4XCHZp2CLukDyCqUdeE00fWA.png)

  

Si se deseas utilizar este modelo, para configurarlo tan solo debes indicar el identificador (estándar o personalizado). 

![](../../docs_assets/images/Prg8KGYomeG_MBUtrphC1xZwAAMuGnnmeQ.png)

  

Este identificador se añade en el objeto dentro de la configuración de listados de la caja.

  

![](../../docs_assets/images/eFHcyjXnmkUnd-1f2GCAFS4yzaCAGNdnMA.png)

  

Para saber mas acerca de como añadir un nuevo listado en la configuración de listados de la caja consulta[ el siguiente artículo.](TPV%20-%20Listados-%20tickets%20y%20otros%20documentos.md)

  

El resultado de la impresión de este modelo estándar es el que vemos a continuación.

  

![](../../docs_assets/images/1whTCuZy7ePYc_0Gysar0ApZIKZEmAAzRw.png)

  

Desde la versión 4.4.2400.40 se incluyen el resto de listados que permitirán sustituir a los listados HTML utilizados actualmente. También quedan incluidos en los datos de Demo y Tienda Core.

  

![](../../docs_assets/images/KkVYHxA9ldjpQJjjQ8hYI36kL7o4h4xurA.png)

  

Los listados disponibles son:

  

<table class="fr-no-borders" style="width: 100%;"><tbody><tr><td dir="ltr" style="width: 24.9652%; vertical-align: top;">Ticket albarán<br/><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043325344006" src="../../../docs_assets/images/3V6rkzMlqmOs7EGvZEsVIlXi0zRh2u7HVA.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 78px;'/></td><td dir="ltr" style="width: 25.0696%; vertical-align: top;">Ticket regalo albarán<br/><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043325344590" src="../../../docs_assets/images/hJJWAhJY6MWCAsWqnQflhKKzI9smT5uUeg.png" style="width: 94px;"/></td><td dir="ltr" style="width: 25%; vertical-align: top;">Ticket factura simplificada<br/><img class="fr-fic fr-dib" data-attachment="[object Object]" data-id="2043348999700" src="../../../docs_assets/images/1vgGRyyjq5pqU1Vkr8N2X2MJ5mcvjAfScA.png" style="width: 95px;"/></td><td dir="ltr" style="width: 24.9652%; vertical-align: top;">Ticket regalo factura<br/><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043325344972" src="../../../docs_assets/images/Ldc9phC1DLf02PJfd3Mb7jePRD8159wR0Q.png" style="width: 109px;"/></td></tr><tr><td dir="ltr" style="width: 24.9652%; vertical-align: top;">Movimientos de caja entrada<br/><img class="fr-fic fr-fil fr-dib" data-attachment="[object Object]" data-id="2043348998735" src="../../../docs_assets/images/LXfZxe2w_TEz0K0ELsgYbRJuG7jkw863Gw.png" style="width: 123px;"/></td><td dir="ltr" style="width: 25.0696%; vertical-align: top;"><span dir="ltr" style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;'> Movimientos de caja y salida</span><br/><img class="fr-fic fr-fil fr-dib" data-attachment="[object Object]" data-id="2043348999142" src="../../../docs_assets/images/r7n_paaFMKSidHsVEs2R7SE9JqAe-dnmBQ.png" style="width: 120px;"/></td><td dir="ltr" style="width: 25%; vertical-align: top;"><span style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;'>Anticipo</span> <img class="fr-fic fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043348999192" src="../../../docs_assets/images/Vx86Yn6kNz1RlefSKlR6GEcapSCpgIJ28g.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 99px;'/></td><td dir="ltr" style="width: 24.9652%; vertical-align: top;"><span style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;'>Vale devolución</span><br/><span dir="ltr" style='color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;'><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043325346948" src="../../../docs_assets/images/fyt1p2assvVMzwame-i65d54T541IvRcnw.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 96px;'/> </span><br/></td></tr><tr><td dir="ltr" style="width: 24.9652%; vertical-align: top;">Tarjeta regalo<br/><img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043325347027" src="../../../docs_assets/images/GotQ1WfixiUwwBtH4FqsDNLlmsdP_6Tb6A.png" style='box-sizing: border-box; border: 0px; vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 101px;'/> </td><td dir="ltr" style="width: 25.0696%; vertical-align: top;">Cobro de efectos<img class="fr-fic fr-fil fr-dib" data-attachment="[object Object]" data-id="2043333507570" src="../../../docs_assets/images/41Is_oFLTJ-MOy8DVL65_yukrvIqbnr0sQ.png" style="width: 142px;"/></td><td dir="ltr" style="width: 25.0000%;">Pedido pendiente<img class="fr-fic fr-fil fr-dib fr-bordered" data-attachment="[object Object]" data-id="2043348999543" src="../../../docs_assets/images/DAOR9mxyzXI6T8REUWOFdLP68ocVUux7UA.png" style='box-sizing: content-box; border: 1px solid rgb(204, 204, 204); vertical-align: top; position: relative; max-width: 100%; cursor: pointer; padding: 0px 1px; margin: 5px auto 5px 0px; display: block; float: none; text-align: left; color: rgb(0, 0, 0); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 13px; font-style: normal; font-variant-ligatures: normal; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px;  text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; width: 92px;'/><br/></td><td dir="ltr" style="width: 24.9652%; vertical-align: top;"><br/><br/></td></tr></tbody></table>

 

  

En la [sección del Personalizador- >diseñador](../TPV%20-%20Personalizador/TPV%20-%20Editor%20y%20diseñador%20de%20documentos%20(modelos%20imprimibles).md).md).md).md).md).md).md).md).md), se explica con mas detalle el uso de esta herramienta y se pueden visualizar casos de uso.

  

    
    
    IMPORTANTE
    En caso de trabajar en modo albarán, si se recibe este error es debido a que no se ha cambiado el modelo AHOR en el listado correspondiente al ticket.

  

  

![](../../docs_assets/images/4NXplp28XQvFFLj1NzmEXGSjDk-F-EvDuw.png)