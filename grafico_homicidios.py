import matplotlib.pyplot as plt

#Temperaturas
# cidade_a = [32, 30, 27, 28, 29, 24]
# cidade_b = [27, 26, 29, 25, 22, 22]
# cidade_c = [17, 19, 15, 20, 25, 26]

#Homicidios
cidade_a = [5, 2, 0, 0, 2, 1]
cidade_b = [2, 1, 2, 4, 3, 6]
cidade_c = [8, 5, 2, 0, 2, 6]

datas = [5, 10, 15, 20, 25, 30]

# Totais
total_a = sum(cidade_a)
total_b = sum(cidade_b)
total_c = sum(cidade_c)

# Criar posições distintas para cada cidade
# posicoes_a = list(range(len(datas)))
# posicoes_b = [pos + 0.25 for pos in posicoes_a]
# posicoes_c = [pos + 0.50 for pos in posicoes_a]

plt.bar(datas,cidade_a, color='r', label=f'Cidade A (Total: {total_a})')
plt.bar(datas,cidade_b, bottom=cidade_a, color='b', label=f'Cidade B (Total: {total_b})')
plt.bar(datas,cidade_c, bottom=[a + b for a, b in zip(cidade_a, cidade_b)], color='g', label=f'Cidade C (Total: {total_c})')
plt.legend()
#plt.xticks(ticks=posicoes_a, labels=datas)
plt.xlabel('Datas')
plt.ylabel('Homicídios')
plt.title('Homicídios nas Cidades em Dias Determinados')



plt.show()



#é possivel alterar as espessuras da barra colocando dentro do plt.bar o 'width=0.25 ou outra espessuara que queira

#também é possivel mudar a barra de vertical para horizontal basta mudar o plt.bar para plt.barh e o wight para height, como no exemplo de linha abaixo
#plt.barh(datas,cidade_a, height=0.25, color='r', label='Cidade A')
