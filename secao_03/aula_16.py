# if / elif      / else
# se / se não se / se não

print('')
entrada = input('Digite y para "ENTRAR" ou n para "SAIR": ')

if entrada == 'y':
    print('')
    print('Você entrou no sistema')
    print('')
    print('esse é o bloco do if')

elif entrada == 'n':
    print('')
    print('Você saiu do sistema')

else:
    print('')
    print('Você não digitou nem entrar e nem sair.')

print('')
print('ESSA FRASE ESTÁ FORA DOS BLOCOS')