# FizzBuzz com um diferencial em Python

FizzBuzz é um jogo de programação simples e clássico, frequentemente usado para ensinar lógica básica e fluxo de controle. O jogo envolve percorrer números de 1 até um limite especificado.

Comecei exibindo uma mensagem de boas-vindas ao usuário com a função print(). Após isso, declarei uma função de verificação chamada fizzbuzz(n). Em seguida, organizei o restante do programa em 4 seções:

Seção 1: exibição da mensagem inicial: utilizei a função print() para apresentar o texto "Welcome to FizzBuzz!" ao usuário, indicando o início do programa.

Seção 2: declaração da função fizzbuzz(n), que recebe um parâmetro, o número a ser analisado, e retorna um texto de acordo com as condições testadas, na seguinte ordem:

Se o número for divisível por 3 e por 7 ao mesmo tempo (n % 3 == 0 and n % 7 == 0), retorna "FizzBuzz". O operador % calcula o resto da divisão, e o resultado 0 indica divisão exata;
Caso contrário, se for divisível apenas por 3, retorna "Fizz";
Caso contrário, se for divisível apenas por 7, retorna "Buzz";
Caso contrário, se o número contiver o dígito 3 (verificado ao converter o número para texto com str(n) e usar o operador in), retorna "Almost Fizz";
Se nenhuma das condições anteriores for verdadeira, retorna o próprio número convertido em texto.

A ordem das condições é importante: a verificação de divisibilidade por 3 e 7 vem primeiro para que esse caso não seja confundido com os casos individuais.

Seção 3: entrada de dados: utilizei a função input() para receber o valor digitado pelo usuário e a função int() para converter essa entrada, que é recebida como texto, em um número inteiro, armazenado na variável n. Esse valor define até qual número a sequência será analisada.

Seção 4: estrutura de repetição e exibição dos resultados: utilizei o laço for com a função range(1, n + 1), que percorre todos os números de 1 até n, inclusive. A cada repetição, a variável i recebe o número atual, que é enviado como parâmetro para a função fizzbuzz(). O resultado retornado é exibido na tela com a função print(), apresentando uma linha para cada número analisado.
