# ERP - Valoración de stock

Desde la versión 4.4.2400 H12 , se ha creado una nueva entrada de menú dentro de GESTION > ALMACÉN para permitir trabajar con la valoración de stock:

![](../../../docs_assets/images/zWtfEamOKvAWI38yz0kabBYQaXEQBY5Ytg.png)

Al ejecutar esta nueva opción de menú, abre una pantalla de filtros y condiciones para la valoración de stock:

![](../../../docs_assets/images/bgJ_PUUZkNYTBbUlOmtO6NSYhutJ5i5Uxw.png)

Los posibles filtros de los datos a valorar son los siguientes:

  * _Fecha_ : es la fecha a la que queremos calcular el stock y su valoración.

  * _Almacén_ : desde-hasta almacén. También podemos seleccionar, en la rejilla inferior más a la izquierda, almacenes de forma discriminada.

  * _Familia_ : desde-hasta familia. También podemos seleccionar, en la 2ª rejilla inferior contando desde la izquierda, familias de forma discriminada en lugar de por rango.

  * _Marca_ : desde-hasta marca. También podemos seleccionar, en la 3ª rejilla inferior contando desde la izquierda, marcas de forma discriminada.

  * _Articulo_ : desde-hasta artículo. También podemos seleccionar, en la rejilla inferior más a la derecha, artículos de forma discriminada.

Además de los filtros, en la pantalla podremos seleccionar opciones de agrupación y análisis especiales de valoración:

  * _Agrupación_ : tenemos varias opciones de agrupar los datos a mostrar;

![](../../../docs_assets/images/7m3PdwtmUV14cAuHCttszOjjgnlfWiaTwA.png)

    * _Desglosado_ : mostrará todos los artículos sin realizar ningún tipo de agrupación.

![](../../../docs_assets/images/tHCd5gBaLUts0klbSFDDOPaElxtGUq602A.png)

    * _Separado por familias_ : los artículos se muestran desglosados, una línea para cada artículo, pero agrupados por familia, con un subtotal por familia al cambiar esta.

![](../../../docs_assets/images/u8iLX7DquT0kDXyt0xUZNegDfno_R99mUg.png)

    * _Agrupado por familias_ : valora el total de los artículos de la familia y muestra solo el valor de la familia, no hay desglose por artículo sino total por familia.

![](../../../docs_assets/images/rSkkct-PoP4CfMblj_FOOhlVHICzrmEkJg.png)

    * _Separado por marcas_ : los artículos se muestran desglosados, una línea para cada artículo, pero agrupados por marca, con un subtotal por marca al cambiar esta.

![](../../../docs_assets/images/3CsqV5Oir7Fm30y3QewK2Jbbkq-aV0-Rjg.png)

    * _Agrupado por marcas_ : valora el total de los artículos de la marca y muestra solo el valor de la marca, no hay desglose por artículo sino total por marca.

![](../../../docs_assets/images/dod_1HK4dCX4IFUD8UBVqL6jLVqLcSVvrQ.png)

    * _Separado por marcas y familias_ : los artículos se muestran desglosados, una línea para cada artículo, pero agrupados por marca como primer nivel y familia como segundo, con un subtotal por marca y por familia al cambiar estas.

![](../../../docs_assets/images/N0ft2010zoYJbDSnUzT9m7voavTYU_vsug.png)

    * _Agrupado por marcas y familias_ : valora el total de los artículos de la marca y muestra solo el valor de la marca, no hay desglose por artículo sino total por marca.

![](../../../docs_assets/images/4Ii1B1sJ_AkVkzMKaTtJ23zfoa5QmJoUmw.png)

  * _Ordenar por descripción_ : si está marcado, se ordena la valoración por descripción del artículo. Si no se marca, el orden es por el idArticulo.

  * _Precio valoración_ : tenemos 4 opciones de valoración a coste y una adicional a precio de venta (tarifa);
    1. _Coste Actual_
    2. _Coste Medio_
    3. _Coste Mínimo_
    4. _Coste Máximo_
    5. _Precio Tarifa_ (venta). En este caso, aparece al lado un nuevo campo donde podemos seleccionar la tarifa o lista de precio que queremos aplicar en la valoración:

![](../../../docs_assets/images/svBgUUKIl-zMGl4ukevlLjfnPeSCxpRjCw.png)

  * _Depósitos venta_ : si se marca esta opción, se muestra la valoración de los depósitos de venta existentes, es decir, la valoración de los almacenes asignados a clientes. No se muestra la valoración de otros almacenes que no sean de depósito de venta.

  * _Depósitos compra_ : si se marca esta opción, se muestra la valoración de los depósitos de compra existentes, es decir, la valoración de los almacenes asignados a proveedores. No se muestra la valoración de otros almacenes que no sean de depósito de compra.

  * _Valoración de depósitos_ : si se marca esta opción y no están marcadas ninguna de las dos anteriores, se incluyen en la valoración de los almacenes seleccionados también los depósitos de compra o venta existentes.

  * _Incluir stocks a cero_ : si se marca esta opción, aparecen también en la valoración las líneas de artículos que no tienen stock (valor cero). Si no se marca, solo aparecen líneas de artículos con stock no nulo.

  * _Incluir stocks negativos_ : si se marca esta opción, aparecen en la valoración líneas de artículos en negativo, lo que implica valoración negativa. Si no se marca, se excluyen de la valoración los stocks negativos.

  * _Incluir artículos de baja_ : si se marca esta opción, aparecen en la valoración artículos de baja (no activos), con su stock y valor. Si no se marca, se excluyen de la valoración los artículos de baja.

  * _Mostrar series_ : si se marca esta opción, los artículos que tengan series se abrirán para mostrar el detalle de valoración por cada serie existente. Si no se marca, la valoración de los artículos con series será agrupada, para el total de las series.

![Captura de pantalla de computadora 
Descripción generada automáticamente](https://s3.amazonaws.com/cdn.freshdesk.com/data/helpdesk/attachments/production/2043290935459/original/6ut1Pr2obqJ0ucDJi10R_RlKB80Nn1Y22g.png?1640283300)

  * _Mostrar lotes/prop._ : Si no se marca el check, la valoración de los artículos con lotes/propiedades será agrupada, para el total de los lotes o propiedades del artículo:

![](../../../docs_assets/images/hPoGKug2JHB0VyELVloNW6MZdJfBNbyI_Q.png)

Si se marca esta opción, los artículos que tengan lotes y/o propiedades (talla y color, por ejemplo), se abrirán para mostrar el detalle de valoración por cada lote/propiedad existente:

![](../../../docs_assets/images/Ldcpeb1hthpvD4rbh6HbiTIiOi0M7n9RAQ.png)

Al marcar la casilla de selección de mostrar lotes/propiedades aparece una adicional que permite, para el caso de los artículos con lote, indicar si queremos ver también el lote externo o de proveedor. Si no se marca esta casilla, solo se visualiza el lote interno del artículo:

![](../../../docs_assets/images/a-w4hBUURZ_NhRlvm7i1PEixMSa0b92wYA.png)

Una vez seleccionados los filtros necesarios, ejecutamos la valoración con el botón situado en la esquina inferior izquierda de la pantalla:

![](../../../docs_assets/images/-veUiYYIjSovhNsDRldZ5neNlPvLw6I5Ag.png)

La pantalla de filtros se cierra y se abre la pantalla de Resultados mostrando la valoración solicitada.

 _Nota importante_ : el proceso de valoración de stock a una fecha determinada implica calcular las unidades de cada artículo (con desglose por lote, serie o propiedad, si es necesario) que hayamos incluido en el filtro. Esto puede suponer un tiempo de ejecución elevado en función del volumen de artículos seleccionados.

El resultado de la valoración de stock se puede  _imprimir_ utilizando el botón de impresión del menú inferior de la pantalla. El listado generado se realiza con los mismos filtros de la pantalla:

![](../../../docs_assets/images/7-du1YI3lZuwwZtuzxEkdMCofOSKP2QS5A.png)