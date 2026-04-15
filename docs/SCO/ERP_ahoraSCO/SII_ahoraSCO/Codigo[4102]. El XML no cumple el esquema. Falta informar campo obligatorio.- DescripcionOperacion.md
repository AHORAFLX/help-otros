# Codigo[4102]. El XML no cumple el esquema. Falta informar campo obligatorio.: DescripcionOperacion

Este mensaje significa que, pese a que en la especificaciones técnicas del SII el campo 'Descripción Operación' es opcional, el campo es requerido para procesar la factura.

Para solucionar el error basta con rellenar este campo. A continuación indicamos cómo lo cumplimenta el proceso estándar del SII.

  

Se obtiene de dos maneras distintas en función del tipo de factura: 

  

\- Facturas y Facturas Proveedor: Se obtiene el valor utilizando la descripción de la familia del artículo.

\- Facturas de Deudor y Acreedor: Se obtiene del campo 'Concepto' en el desglose de la factura.