T=int(input('enter temperature: '))
H=int (input('enter humidity: '))

if(T>=30 and H>=90):
    print('weather is hot and humid:')
elif(T>=30 and H<90):
    print('weather is hot :')
elif(T<30 and H>=90):
    print('weather is cool and humid:')
else:
    print('weather is cool:')