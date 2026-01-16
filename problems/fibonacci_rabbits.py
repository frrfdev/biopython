#!/usr/bin/env python3
"""
Script para calcular o número de pares de coelhos após n meses,
onde cada par de coelhos em idade reprodutiva produz k pares de filhos.

Este é uma variação da sequência de Fibonacci clássica.
Fórmula: F(n) = F(n-1) + k * F(n-2)
onde:
- n = número de meses
- k = número de pares de filhos que cada par reprodutivo produz
"""

def calculate_rabbits(n, k):
    """
    Calcula o número de pares de coelhos após n meses.
    
    Args:
        n: Número de meses (n ≤ 40)
        k: Número de pares de filhos por par reprodutivo (k ≤ 5)
        
    Returns:
        Número total de pares de coelhos após n meses
        
    Nota:
        - F1 = 1 (começamos com 1 par jovem)
        - F2 = 1 (par jovem torna-se reprodutivo, ainda não tem filhos)
        - F(n) = F(n-1) + k * F(n-2) para n > 2
    """
    # Casos base
    if n == 1:
        return 1
    if n == 2:
        return 1
    
    # Usar programação dinâmica para calcular F(n)
    # Inicializar com F(1) e F(2)
    fn_minus_2 = 1  # F(n-2)
    fn_minus_1 = 1  # F(n-1)
    
    # Calcular iterativamente de F(3) até F(n)
    for month in range(3, n + 1):
        # F(n) = F(n-1) + k * F(n-2)
        fn = fn_minus_1 + k * fn_minus_2
        
        # Atualizar para a próxima iteração
        fn_minus_2 = fn_minus_1
        fn_minus_1 = fn
    
    return fn_minus_1

def calculate_rabbits_with_details(n, k):
    """
    Calcula e mostra detalhes do cálculo dos coelhos mês a mês.
    
    Args:
        n: Número de meses
        k: Número de pares de filhos por par reprodutivo
        
    Returns:
        Número total de pares de coelhos após n meses
    """
    if n < 1:
        return 0
    
    # Armazenar todos os valores para mostrar detalhes
    rabbits = [0] * (n + 1)
    rabbits[0] = 0  # Não usado, apenas para indexação
    if n >= 1:
        rabbits[1] = 1
    if n >= 2:
        rabbits[2] = 1
    
    # Calcular iterativamente
    for month in range(3, n + 1):
        rabbits[month] = rabbits[month - 1] + k * rabbits[month - 2]
    
    return rabbits

def main():
    """
    Função principal para executar o cálculo dos coelhos de Fibonacci.
    """
    # Exemplo: n=5 meses, k=3 pares de filhos por geração
    n = 33
    k = 4
    
    print("=" * 70)
    print("COELHOS DE FIBONACCI COM REPRODUÇÃO GENERALIZADA")
    print("=" * 70)
    print()
    
    print("Parâmetros:")
    print(f"  n = {n} (número de meses)")
    print(f"  k = {k} (pares de filhos por par reprodutivo)")
    print()
    
    # Calcular com detalhes
    rabbits = calculate_rabbits_with_details(n, k)
    result = rabbits[n]
    
    print("Evolução mês a mês:")
    print("-" * 50)
    
    for month in range(1, n + 1):
        if month <= 2:
            explanation = "Casos base"
        else:
            reproductive = rabbits[month - 2]
            new_pairs = k * reproductive
            previous_total = rabbits[month - 1]
            explanation = f"{previous_total} + {k}×{reproductive} = {new_pairs} novos pares"
        
        print(f"  Mês {month:2d}: F({month}) = {rabbits[month]:4d}  // {explanation}")
    
    print("-" * 50)
    print()
    
    # Mostrar resultado final
    print("Resultado:")
    print("-" * 30)
    print(f"  Total após {n} meses: {result} pares de coelhos")
    print("-" * 30)
    print()
    
    # Comparar com Fibonacci clássico (k=1)
    print("Comparação com Fibonacci clássico (k=1):")
    print("-" * 50)
    fibonacci_classic = calculate_rabbits(n, 1)
    rabbits_generalized = calculate_rabbits(n, k)
    ratio = rabbits_generalized / fibonacci_classic if fibonacci_classic > 0 else 0
    print(f"  Fibonacci clássico:  {fibonacci_classic} pares")
    print(f"  Com k={k}:            {rabbits_generalized} pares")
    print(f"  Razão de crescimento: {ratio:.2f}x")
    print("-" * 50)
    print()
    
    # Mostrar a fórmula geral
    print("Fórmula de recorrência:")
    print("-" * 40)
    print(f"  F(1) = 1")
    print(f"  F(2) = 1")
    print(f"  F(n) = F(n-1) + {k} × F(n-2)")
    print("-" * 40)
    print()
    
    # Explicar o problema
    print("Explicação:")
    print("-" * 40)
    print("  • Começamos com 1 par de coelhos jovens (não reprodutivos)")
    print("  • No mês 2, eles se tornam reprodutivos")
    print("  • A partir do mês 3, cada par reprodutivo gera k pares de filhos")
    print("  • Pares reprodutivos continuam vivos e reprodutivos")
    print("  • Pares jovens precisam de 1 mês para se tornar reprodutivos")
    print("-" * 40)
    print()
    
    print("=" * 70)

if __name__ == "__main__":
    main()
