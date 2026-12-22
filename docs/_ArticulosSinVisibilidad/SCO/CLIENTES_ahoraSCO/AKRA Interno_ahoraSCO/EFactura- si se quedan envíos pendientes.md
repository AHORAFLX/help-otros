# EFactura- si se quedan envíos pendientes

```sql
select * from Envios_Mail_Pendientes_Errores where IdDocObjeto=20141

  

  

Select * from Facturas_Cli_Cab where iddoc in (Select IdDocObjeto from Envios_Mail_Pendientes)

  

  

Select * from Facturas_Cli_Cab where Idfactura in (Select Right(WHEREList, 4) from Envios_Mail_Pendientes)

  

  

Select * from CEESI_Informes_Campos Where EtiquetaXML like '%Discount%' and idinforme =50

  

  

select * FROM funFacturaE_v321_Lin(2954)
```