#!/bin/bash

echo "==============================="
echo "       CALCULADORA SHELL       "
echo "==============================="

read -p "Digite o primeiro numero: " numero1
read -p "Digite o segundo numero: " numero2

echo ""
echo "Escolha a operação desejada:"
echo "1 - Soma"
echo "2 - Subtração"
echo "3 - Multiplicação"
echo "4 - Divisão"
echo ""

read -p "Digite o numero da operação desejada: " operacao

case $operacao in
  1)
    resultado=$(echo "$numero1 + $numero2" | bc)
    echo "Resultado da soma: $resultado"
    ;;
  2)
    resultado=$(echo "$numero1 - $numero2" | bc)
    echo "Resultado da subtração: $resultado"
    ;;
  3)
    resultado=$(echo "$numero1 * $numero2" | bc)
    echo "Resultado da multiplicação: $resultado"
    ;;
  4)
    if [ "$numero2" -eq 0 ]; then
      echo "Erro: divisão por zero não é permitida."
    else
      resultado=$(echo "scale=2; $numero1 / $numero2" | bc)
      echo "Resultado da divisão: $resultado"
    fi
    ;;
  *)
    echo "Operação inválida. Por favor, escolha entre 1, 2, 3 ou 4."
    ;;
esac
