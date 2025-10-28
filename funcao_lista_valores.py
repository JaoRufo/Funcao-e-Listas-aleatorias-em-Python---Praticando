from random import randint

def calculos(lis):
    menor, maior = min(lis), max(lis)

    lisneg = [v for v in lis if v < 0]
    medianeg = sum(lisneg) / len(lisneg)

    qtde10 = 0
    for v in lis:
        if v % 10 == 0:
            qtde10 += 1

    maior_par = max([v for v in lis if v % 2 == 0])
    menor_imp = min([v for v in lis if v % 2 != 0])
    difmm = maior_par - menor_imp

    return menor, maior, medianeg, qtde10, difmm

# programa principal

def main():
    lis = sorted([randint(-20, 20) for _ in range(15)])
    print(f'Lista ordenada: {lis}')
    me, ma, med, q10, dif = calculos(lis)
    print(f'\nMenor e maior valor da lista: {me} e {ma}')
    print(f'\nMédia aritmética dos negativos = {med:.3f}')
    print(f'\nQtde de múltiplos de 10 = {q10}')
    print(f'\nDiferença do maior par e do menor ímpar = {dif}')

main()