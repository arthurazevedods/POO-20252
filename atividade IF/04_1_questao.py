ano = int(input('Ano: '))
if (ano % 4 == 0):
    if (ano % 100 == 0):
        if (ano % 400 == 0):
            print('Bissexto')
        else:
            print('Não é bissexto')
    else:
        print('Bissexto')
else:
    print('Não é bissexto')

#1600   Bissexto (divisível por 400)
#1700   Não bissexto (divisível por 100, mas não por 400)
#1804   Bissexto (divisível por 4)
#1900   Não bissexto (divisível por 100, mas não por 400)
#1996   Bissexto (divisível por 4)
#2000   Bissexto (divisível por 400)
#2001   Não bissexto
#2004   Bissexto (divisível por 4)
#2021   Não bissexto
#2024   Bissexto (divisível por 4)