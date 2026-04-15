# TPV - Caso práctico 2: Incrustar aplicación externa en ventana de desglose

En este caso práctico vamos a ver la posibilidad de dividir en 2 partes la pantalla del desglose y la incrustación de una aplicación externa. En esta personalización profundizaremos menos en los detalles y nos basaremos en la parte general de la personalización. Para un análisis pormenorizado recomendamos: [Caso práctico 1: Solicitud de código postal antes del cobro](TPV%20-%20Caso%20práctico%201-%20Solicitud%20de%20código%20postal%20antes%20del%20cobro.md).

  

En primer lugar entramos en el menú superior derecha del personalizador y seleccionamos la opción de editar modelos.

  

Una vez dentro, pulsamos sobre el desplegable de selección de modelos y clickamos sobre Entorno - > Layout principal estándar -> layout principal estándar.

![](../../docs_assets/images/x3mmVEefjJ4oDDpeDo9xHpw_zTbBotHnYQ.png)  

  

Una vez seleccionado el layout debemos cambiar la distribución de la sección para que seposicionen horizontalmente el panel del desglose de ticket y el nuevo iframe que insertaremos.

  

Para ello seleccionamos la sección Panel central dentro de Esquema de modelo:

![](../../docs_assets/images/v7w-PolqzdxijwClsniQAm-XEDovYKWkyw.png)  

  

Y abrimos el desplegableDiseño - > Distribución y cambiamos la visualización a Flexible

![](../../docs_assets/images/Rr-T-DptTHOBzd3Mup02aiBh0XWA1QPydQ.png)

  

Una vez ajustada la distribución de los elementos de la sección vamos dar una anchura del50% al componente Desglose Ticket para que ocupe la mitad del espacio disponible de la sección que acabamos de ajustar. Primer seleccionamos el componente:

  

![](../../docs_assets/images/Oht19KqqLGOF1gMZUr-d9DKxr3VbUOqryw.png)

  

Una vez seleccionado abrimos el desplegable Diseño - > Tamaño y fuente y le indicamos un ancho del 50% :

![](../../docs_assets/images/U1OublxFVFwyEUPPA37EyHJdD_fWgJnrmQ.png)

  

Posteriormente, vamos a añadir el Iframe que contendrá la aplicación que queremos insertar. Para ello volvemos a seleccionar la sección Panel Central y abrimos el desplegable Componentes - > Componente -> Iframe

  

![](../../docs_assets/images/CEiXtd95Iyvsy_IRLEW_hFwWvCCiUOCP2Q.png)

  

Una vez añadido el Iframe vamos a darle un ancho del 50% de la misma forma que le hemos dado al Desglose ticket para que ocupe la otra mitad del espacio disponible de la sección Panel central y un alto del 100%.

  

![](../../docs_assets/images/Mglq5z0YxDRBPq1sQdBgsZAmexJtCL1v1g.png)

  

Una vez ajustados los tamaños vamos a indicar la URL que queremos que cargue la aplicación. Para ello abrimos el desplegable Parametría e introducimos la dirección que queramos en el campo URL.

  

![](../../docs_assets/images/VOHZV29elVftoXLQFpNYr_x63pvMUhc64Q.png)

  

  

Pulsamos el botón Guardar y ya tendríamos la aplicación integrada en el componente principal al entrar de nuevo en AHORA-TPV.

  

![](../../docs_assets/images/5jRlucy5iHovfvL9vjN37theF_mRNlbcEQ.png)