def calculadora_imc(peso, altura):
    imc = peso / (altura**2)
    return imc


def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif 18.5 <= imc < 25:
        return "Peso normal"
    elif 25 <= imc < 30:
        return "Sobrepeso"
    elif 30 <= imc < 35:
        return "Obesidade grau 1"
    elif 35 <= imc < 40:
        return "Obesidade grau 2"
    else:        
        return "Obesidade grau 3"
    

def main():
    nome = input("Digite seu nome: ")
    peso = float(input("Digite seu peso em kg:" ))
    altura = float(input("Digite sua altura em metros:" ))
    imc = calculadora_imc(peso,altura)
    classificacao = classificar_imc(imc)
    print(f"{nome}, seu IMC é: {imc:.2f} e sua classificação é {classificacao}")


if __name__ == "__main__":
    main()