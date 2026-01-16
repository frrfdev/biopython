#!/usr/bin/env python3
"""
Calcula o valor esperado de descendentes com fenótipo dominante.

Problema: Dados os números de casais com cada genótipo, calcular o número
esperado de filhos que exibirão o fenótipo dominante, assumindo que cada
casal tem exatamente 2 filhos.

Genótipos e probabilidade de fenótipo dominante:
1. AA-AA  → 100% (1.00) - todos os filhos são AA
2. AA-Aa  → 100% (1.00) - todos os filhos têm pelo menos um A
3. AA-aa  → 100% (1.00) - todos os filhos são Aa (heterozigotos)
4. Aa-Aa  →  75% (0.75) - 1/4 aa, 3/4 com fenótipo dominante
5. Aa-aa  →  50% (0.50) - 1/2 Aa, 1/2 aa
6. aa-aa  →   0% (0.00) - todos os filhos são aa
"""


def calculate_expected_offspring(couples, offspring_per_couple=2):
    """
    Calcula o valor esperado de descendentes com fenótipo dominante.

    Args:
        couples: Lista de 6 inteiros representando o número de casais
                 para cada genótipo [AA-AA, AA-Aa, AA-aa, Aa-Aa, Aa-aa, aa-aa]
        offspring_per_couple: Número de filhos por casal (padrão: 2)

    Returns:
        Valor esperado de descendentes com fenótipo dominante
    """
    # Probabilidades de fenótipo dominante para cada cruzamento
    probabilities = [1.0, 1.0, 1.0, 0.75, 0.5, 0.0]

    # Calcular o valor esperado
    expected = 0.0
    for i in range(6):
        expected += couples[i] * probabilities[i]

    # Multiplicar pelo número de descendentes por casal
    expected *= offspring_per_couple

    return expected


def main():
    """Função principal para demonstrar o cálculo."""
    print("=" * 70)
    print("VALOR ESPERADO DE DESCENDENTES COM FENÓTIPO DOMINANTE")
    print("=" * 70)
    print()

    # Probabilidades para cada tipo de cruzamento
    print("Probabilidades de fenótipo dominante por cruzamento:")
    print("-" * 60)
    genotypes = [
        "AA-AA  → 100% (1.00)",
        "AA-Aa  → 100% (1.00)",
        "AA-aa  → 100% (1.00)",
        "Aa-Aa  →  75% (0.75)",
        "Aa-aa  →  50% (0.50)",
        "aa-aa  →   0% (0.00)",
    ]
    for gt in genotypes:
        print(f"  {gt}")
    print("-" * 60)
    print()

    # Exemplo do dataset
    print("Exemplo do dataset:")
    print("-" * 50)
    sample = [17631, 18175, 18180, 16489, 16285, 17867]
    print(f"  Input: {' '.join(map(str, sample))}")
    print()

    # Cálculo detalhado
    print("  Cálculo detalhado:")
    print("  " + "-" * 45)
    expected_detail = 0
    probabilities = [1.0, 1.0, 1.0, 0.75, 0.5, 0.0]
    genotype_names = ["AA-AA", "AA-Aa", "AA-aa", "Aa-Aa", "Aa-aa", "aa-aa"]

    for i in range(6):
        if sample[i] > 0:
            contribution = sample[i] * probabilities[i]
            expected_detail += contribution
            print(f"    {sample[i]} casal(ais) {genotype_names[i]} × {probabilities[i]:.2f} = {contribution:.2f}")
    print("  " + "-" * 45)
    print(f"    Subtotal: {expected_detail:.2f}")
    print(f"    × 2 filhos por casal = {expected_detail * 2:.2f}")
    print("-" * 50)
    print()

    result = calculate_expected_offspring(sample)
    print(f"  ✓ Resultado: {result}")
    print()

    # Explicação da fórmula
    print("Fórmula geral:")
    print("-" * 50)
    print("  E = 2 × (c₁×1.0 + c₂×1.0 + c₃×1.0 + c₄×0.75 + c₅×0.5 + c₆×0.0)")
    print()
    print("  onde c₁ a c₆ são os números de casais de cada genótipo")
    print("  e o fator 2 representa os 2 filhos por casal")
    print("-" * 50)
    print()

    print("=" * 70)


if __name__ == "__main__":
    main()
