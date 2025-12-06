def calcular_imc(peso, altura):
    imc = peso / (altura * altura)
    return round(imc, 2)

def classificar_imc(imc):
    if imc < 18.5:
        return "abaixo do peso"
    elif imc < 24.9:
        return "peso normal"
    elif imc < 29.9:
        return "Sobrepeso"
    else:
        return "Obesidade"


def ler_altura_segura():
    while True:
        try:
            entrada = input("Digite sua altura (ex: 1.75): ")
            entrada = entrada.replace(',', '.')
            altura = float(entrada)

            if altura > 3:
                print(f"Aviso: Você digitou {altura}. Convertendo para {altura / 100} metros.")
                altura = altura / 100

            if 0.5 < altura < 3.0:
                return altura
            else:
                print("Erro: Altura inválida. Digite um valor entre 0.50 e 3.00.")

        except ValueError:
            print("Erro: Digite apenas números!")


if __name__ == "__main__":
    print("--- CALCULADORA DE IMC ---")

    try:

        minha_altura = ler_altura_segura()
        entrada_peso = input("Digite seu peso (kg): ").replace(',', '.')
        meu_peso = float(entrada_peso)

        resultado_imc = calcular_imc(meu_peso, minha_altura)
        categoria = classificar_imc(resultado_imc)

        print("-" * 30)
        print(f"Seu IMC é: {resultado_imc}")
        print(f"Classificação: {categoria}")
        print("-" * 30)

    except ValueError:
        print("Erro: O peso precisa ser um número.")