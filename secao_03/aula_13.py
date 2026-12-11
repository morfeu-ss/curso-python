nome = 'Bibi Souza'
altura = 1.59
peso = 92
imc = peso / (altura ** 2)

# os ... 3 pontinhos são usados para indicar que o código continua na próxima linha, mas não é necessário usá-los aqui.
# print(...)

"f-strings são uma forma de formatar strings de maneira mais legível e concisa."
"Elas permitem incluir expressões dentro de chaves {} que serão avaliadas"
"e substituídas pelo seu valor."

linha_1 = f'{nome} tem {altura:.2f} de altura'
linha_2 = f'pesa {peso} quilos e seu IMC é: {imc:.2f}'

print(linha_1)
print(linha_2)