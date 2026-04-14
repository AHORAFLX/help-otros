# Script - Expresión regular de validación de emails

###

### Scripts varios

```vb
Sub Main ()
 lemail=inputbox ("ingrese email")
 if not regExpTest (lemail) then
 msgbox "Email no válido"
 else
 msgbox "email válido"
 end if
end sub

Function RegExpTest(sEmail)
 RegExpTest = false
 Dim regEx, retVal
 Set regEx = New RegExp

 ' Create regular expression:
 regEx.Pattern ="^[\w-\.]{1,}\@([\da-zA-Z-]{1,}\.){1,}[\da-zA-Z-]{2,3}$"

 ' Set pattern:
 regEx.IgnoreCase = true

 ' Set case sensitivity.
 retVal = regEx.Test(sEmail)

 ' Execute the search test.
 If not retVal Then
 exit function
 End If

 RegExpTest = true
End Function
```
#####

##### Autor: Daniel Ernesto Lutz Llano