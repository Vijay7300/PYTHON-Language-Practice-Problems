'''  52.	Extract username from a given email.
Eg if the email is nitish24singh@gmail.com then the username should be nitish24singh  '''


str=input('enter the email: ')

j=-1
for i in str:
    if  i == '@' or i=='#' or i=='$' or i=='%'  or i=='&' or i=='!' :
        j=j+1
        break
    else:
        j=j+1
        

print('User Name is : ',str[0:j])
    
       