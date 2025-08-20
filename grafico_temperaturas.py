from matplotlib import pyplot as plt

eixo_x_dias = [1,5,10,15,20,25,30]
eixo_y_temp_max = [28,29,25,32,34,36,31]
eixo_y_temp_min = [21,22,17,23,23,24,20]

plt.title('Temperaduras máximas e mínimas')
plt.xlabel('Data')
plt.ylabel('Temperatura')

plt.plot(eixo_x_dias, eixo_y_temp_max, color='b', linestyle='--', marker='o', label='Temp Máx')
plt.plot(eixo_x_dias, eixo_y_temp_min, color='r', linewidth=3, label='Temp Mín')

plt.legend()
#plt.grid(True)
plt.axis([1,31,5,45])
print(plt.axis())

#plotar grafico de uma função, como f(x) = x³ + 1
#x = range(1,11,1)
#plt.plot(x, [(val**3 + 1) for val in x])

plt.savefig('grafico.png')

plt.show()


#para salvar o arquivo direto no codigo basta colocar: plt.savefig('(nome do arquivo).png')

#a legenda do grafico pode mudar , dentro do plt.legend(loc='lower right') e pode colocar nos lados que quiser apenas trocar os nomes ou
#  se não souber uma posição ideial podemos colocar o nome 'best' para automaticamente colocar