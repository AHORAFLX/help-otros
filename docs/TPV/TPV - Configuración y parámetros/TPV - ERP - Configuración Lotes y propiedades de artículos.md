# TPV - ERP - Configuración Lotes y propiedades de artículos

La configuración del resto de parámetros que se encuentran en el Asistente de configuración fuera de la sección Tiendacore, se aplicará en función de la forma de trabajo de la empresa. Esto hace referencia a la funcionalidad de AHORA TPV , la cual se podrá trabajar con artículos que tengan propiedades como la talla y el color o también artículos que provengan de lotes.

  

### Configurar Artículos con propiedades

  

En caso de que querer trabajar con artículos con propiedades, se deberán habilitar los parámetros necesarios para trabajar con artículos y sus propiedades.

  

Para ampliar información consulte el [siguiente Manual.](https://ayuda.ahora.es/erp/2026.03/ERP/Log%C3%ADstica%20-%20Gesti%C3%B3n%20de%20propiedades/Log%C3%ADstica%20-%20Tallas%20y%20Colores%20-%20Alta%20de%20art%C3%ADculos%20con%20propiedades/)

  

  

### Configurar Lotes

  

Si dicho artículo trabaja con lotes, se tendría que haber habilitado de antemano los parámetros para trabajar con lotes y dado entrada en nuestro stock a esos artículos con lotes. Una vez hecho, ya podremos seleccionarlos en el TPV de forma automática cuando seleccionemos el artículo en el buscador. 

Desde el Asistente de configuración, se puede activar el trabajo con Lotes. Para ello, se debe seleccionar la opción "Gestión de Almacén" del menú lateral (dentro del módulo Tiendacore o Ahora Express), seleccionar Lotes y marcar el campo de tipo check "Usar lotes".

  

![](../../docs_assets/images/Ky1U1JlsFwL2lbyrlU1PVHlNRSJSqkXIZg.png)

  

Se activarán una serie de opciones configurables según la forma de trabajar.

  

![](../../docs_assets/images/7K9gGPuAfwnKKw9wr8wvEDAYH1qiGUjPTA.png)

  

 * NOTA: Desde la versión 4.4.2300 hotfix 20, para poder personalizar el orden mostrado de los lotes en las líneas de artículos, se ha añadido el procedimiento _pTPV_Articulos_Almacenes_Lotes_Personalizado_. Si éste devuelve _Return -2_ , saltará el procedimiento estándar

