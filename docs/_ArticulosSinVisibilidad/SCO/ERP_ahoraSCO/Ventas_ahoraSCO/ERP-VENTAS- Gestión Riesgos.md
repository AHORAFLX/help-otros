# ERP-VENTAS- Gestión Riesgos

Cuando necesitemos controlar el riesgo que tenemos asumido en nuestros clientes, podemos activar la funcionalidad de control de riesgos.

  

<div class="video-wrapper"><iframe src="https://www.youtube.com/embed/OypbpmG8h-g??&amp;wmode=opaque&amp;wmode=opaque" title="YouTube video player" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>

  

  

Parámetros

  

Para activar dicha configuración, debemos configurar los parámetros:  
  

.- COMPROBACION_RIESGO_OBLIGATORIA Activa la comprobación de riesgos.  
  

.- RIESGO_BLOQUEA Indica si el riesgo bloquea la creación de pedidos y contratos. Si esta a OFF, simplemente nos avisa cuando el riego este excedido. 

  

  

Riesgo asegurado  
  
Dispondremos de la opción de distinguir entre el riesgo asegurado y el riesgo que queremos que controle el ERP.

  

Desde el menú cliente, mediante la opción "Asignar Empresas de Crédito" podremos informar del riesgo que hemos solicitado y asegurado con nuestros proveedores de riesgo. Así como el historial de todas las solicitudes de valoraciones de riego realizada. 

  

![](../../../../docs_assets/images/JBOI7C9OylUu9D0bECYov78YK50ppIUrXQ.png)

  

![](../../../../docs_assets/images/xem0-dQ3NSTOX0tQIwovVZCieFNpw0b2wg.png)

  

Para que un proveedor sea considerado como proveedor de riesgo. Se deberá de marcar en su ficha, indicando en el campo filtro, que se trata de un proveedor de "Crédito y Caución"

  

![](../../../../docs_assets/images/SEYECNYXExbkKf0YVKw4HlHF2kTPqXkBRw.png)

  

  

  

  

Comprobación de riesgo

  

El ERP verificara que nivel de riesgo estamos asumiendo en cada cliente y lo comprobara contra el límite de riesgo que hemos indicado en cada cliente. Lo informaremos en la pestaña económicos de la ficha del cliente. 

  

Si el riesgo calculado supera el valor informado, se activara la gestión de riesgos. Por tanto si...

  

.- Parámetro RIESGO_BLOQUEA=ON. El ERP no nos permite realizar esa operación o cambio. 

.- Parámetro RIESGO_BLOQUEA=OFF. El ERP no nos avisara que estamos excediendo el riesgo, Pero nos permitirá realizar esa operación o cambio.

  

```vb
EXCEPCIÓN. Si esta el parámetro a ON, pero esta marcado en ese cliente el check de No bloquea riesgo. Para ese cliente se asumiría que el parámetro esta a OFF.
```
![](../../../../docs_assets/images/DICAKXzEVoCCdUNN4eP5nczzdupKXR6FMQ.png)

  

Resumen del riesgo 

  

Independiente del parámetro COMPROBACION_RIESGO_OBLIGATORIA. Desde la pestaña económicos de cualquier cliente, disponemos de la opción de ver el resumen del riesgo de cada cliente. "Botón resumen" 

  

Donde veremos la composición del riesgo de este cliente y el de todas sus plantas. El riesgo final, sera el resultado de sumar todos los riegos y restar los anticipos y fianzas que aún estén pendientes de gestionar. 

  

![](../../../../docs_assets/images/Tuc1QgKQ33eOWQYQPYWlHfmpkVrwmUMkOA.png)