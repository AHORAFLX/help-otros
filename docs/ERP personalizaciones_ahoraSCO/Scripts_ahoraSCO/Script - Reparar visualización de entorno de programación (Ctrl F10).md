# Script - Reparar visualización de entorno de programación (Ctrl F10)

###

### Scripts varios

Seguramente alguna vez se os han desconfigurado los paneles en el CTRL+F10, se os ha ocultado uno de ellos o han desaparecido por arte de magia.
Ejecutando este BAT se resetean los paneles al estado inicial.

Código ejemplo

reg delete "HKEY_CURRENT_USER\Software\Ahora Soluciones\frmConfiguradorForms\DockingPaneLayouts" /f

pause

##### Autor: Daniel Ernesto Lutz Llano