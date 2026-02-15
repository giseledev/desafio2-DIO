nomeJogador = input("Qual o seu nome? ")
vitorias = int(input("Informe a quantidade de suas vitórias: "))
derrotas = int(input("Quantas derrotas você já teve? "))

def rankeadas(vitorias, derrotas):
    return vitorias - derrotas

saldoRankeadas = rankeadas(vitorias, derrotas)
vitorias = saldoRankeadas

if vitorias <= 10:
    nivel = "Ferro"

elif 11 <= vitorias <= 20:
    nivel = "Bronze"

elif 21 <= vitorias <= 50:
    nivel = "Prata"

elif 51 <= vitorias <= 80:
    nivel = "Ouro"

elif 81 <= vitorias <= 90:
    nivel = "Diamante"

elif 91 <= vitorias <= 100:
    nivel = "Lendário"

else:  # vitorias >= 101
    nivel = "Imortal"

print(f"O(a) Herói {nomeJogador} tem de saldo de {saldoRankeadas} ponto(s) e está no nível de {nivel}")