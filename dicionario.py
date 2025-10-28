Semana = {1:"Dia do Trabalhador",
          2:"Dia da Independencia",
          3:"Nossa senhora aparecida",
          4:"Finados",
          5:"Consciencia Negra",
          6:"Natal",
          7:"Revoluçao Constitucional",
          8:"Aniversario da Cidade"}
Numero = int(input("Qual feriado voce quer?"))
print(Semana[Numero])
Semana[1]="Ano novo"
print(Semana[1])
del Semana[7]
print(Semana)