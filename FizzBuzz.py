# FizzBuzz com um diferencial

# Seção 1: exibição da mensagem inicial
print("Welcome to FizzBuzz!")

# Seção 2: declaração da função fizzbuzz(n)
def fizzbuzz(n):
    if n % 3 == 0 and n % 7 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 7 == 0:
        return "Buzz"
    elif "3" in str(n):
        return "Almost Fizz"
    else:
        return str(n)

# Seção 3: entrada de dados
n = int(input())

# Seção 4: estrutura de repetição e exibição dos resultados
for i in range(1, n + 1):
    print(fizzbuzz(i))
