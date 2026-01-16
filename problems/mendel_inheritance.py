#!/usr/bin/env python3
"""
Script para calcular a probabilidade de dois organismos produzirem
um descendente com fenótipo dominante (possuindo alelo dominante).

Genótipos:
- k: homozigoto dominante (AA)
- m: heterozigoto (Aa)
- n: homozigoto recessivo (aa)

Fenótipo dominante ocorre quando o descendente tem pelo menos um alelo 'A':
- AA, Aa ou aA (dominantes)
- aa (recessivo)
"""

def calculate_dominant_probability(k, m, n):
    """
    Calcula a probabilidade de dois organismos produzirem descendente
    com fenótipo dominante.
    
    Args:
        k: Número de indivíduos homozigotos dominantes (AA)
        m: Número de indivíduos heterozigotos (Aa)
        n: Número de indivíduos homozigotos recessivos (aa)
        
    Returns:
        Probabilidade de descendente com fenótipo dominante
    """
    total = k + m + n
    
    # Probabilidades de selecionar cada genótipo
    p_AA = k / total
    p_Aa = m / total
    p_aa = n / total
    
    # Probabilidades de pares (considerando sem reposição)
    # AA x AA
    p_AA_AA = p_AA * ((k - 1) / (total - 1)) if k >= 2 else 0
    # AA x Aa
    p_AA_Aa = p_AA * (m / (total - 1)) if k >= 1 and m >= 1 else 0
    # AA x aa
    p_AA_aa = p_AA * (n / (total - 1)) if k >= 1 and n >= 1 else 0
    # Aa x AA
    p_Aa_AA = p_Aa * (k / (total - 1)) if m >= 1 and k >= 1 else 0
    # Aa x Aa
    p_Aa_Aa = p_Aa * ((m - 1) / (total - 1)) if m >= 2 else 0
    # Aa x aa
    p_Aa_aa = p_Aa * (n / (total - 1)) if m >= 1 and n >= 1 else 0
    # aa x AA
    p_aa_AA = p_aa * (k / (total - 1)) if n >= 1 and k >= 1 else 0
    # aa x Aa
    p_aa_Aa = p_aa * (m / (total - 1)) if n >= 1 and m >= 1 else 0
    # aa x aa
    p_aa_aa = p_aa * ((n - 1) / (total - 1)) if n >= 2 else 0
    
    # Probabilidade de fenótipo dominante para cada par
    # AA x qualquer: sempre 100% (AA, Aa)
    # Aa x Aa: 75% (25% AA, 50% Aa, 25% aa)
    # Aa x aa: 50% (50% Aa, 50% aa)
    # aa x aa: 0% (100% aa)
    
    dominant_prob = (
        p_AA_AA * 1.0 +      # AA x AA → 100%
        p_AA_Aa * 1.0 +      # AA x Aa → 100%
        p_AA_aa * 1.0 +      # AA x aa → 100%
        p_Aa_AA * 1.0 +      # Aa x AA → 100%
        p_Aa_Aa * 0.75 +     # Aa x Aa → 75%
        p_Aa_aa * 0.50 +     # Aa x aa → 50%
        p_aa_AA * 1.0 +      # aa x AA → 100%
        p_aa_Aa * 0.50 +     # aa x Aa → 50%
        p_aa_aa * 0.0        # aa x aa → 0%
    )
    
    return dominant_prob

def calculate_recessive_probability(k, m, n):
    """
    Calcula a probabilidade de descendente recessivo (mais simples).
    
    Descendente recessivo só ocorre quando:
    - aa x aa (100% aa)
    - Aa x Aa (25% aa)
    - Aa x aa (50% aa)
    - aa x Aa (50% aa)
    
    Args:
        k, m, n: Contagens de genótipos
        
    Returns:
        Probabilidade de descendente com fenótipo recessivo
    """
    total = k + m + n
    
    p_AA = k / total
    p_Aa = m / total
    p_aa = n / total
    
    # Probabilidades de pares
    p_AA_AA = p_AA * ((k - 1) / (total - 1)) if k >= 2 else 0
    p_Aa_Aa = p_Aa * ((m - 1) / (total - 1)) if m >= 2 else 0
    p_Aa_aa = p_Aa * (n / (total - 1)) if m >= 1 and n >= 1 else 0
    p_aa_Aa = p_aa * (m / (total - 1)) if n >= 1 and m >= 1 else 0
    p_aa_aa = p_aa * ((n - 1) / (total - 1)) if n >= 2 else 0
    
    # Probabilidade de recessivo
    recessive_prob = (
        p_Aa_Aa * 0.25 +    # Aa x Aa → 25% aa
        p_Aa_aa * 0.50 +    # Aa x aa → 50% aa
        p_aa_Aa * 0.50 +    # aa x Aa → 50% aa
        p_aa_aa * 1.0        # aa x aa → 100% aa
    )
    
    return recessive_prob

def main():
    """
    Função principal para executar o cálculo de probabilidade mendeliana.
    """
    print("=" * 70)
    print("HERANÇA MENDELIANA - PROBABILIDADE DE FENÓTIPO DOMINANTE")
    print("=" * 70)
    print()
    
    # Exemplo do dataset
    k = 17  # homozigotos dominantes (AA)
    m = 22  # heterozigotos (Aa)
    n = 24  # homozigotos recessivos (aa)
    
    print("Parâmetros:")
    print("-" * 40)
    print(f"  k = {k} (homozigotos dominantes AA)")
    print(f"  m = {m} (heterozigotos Aa)")
    print(f"  n = {n} (homozigotos recessivos aa)")
    print(f"  Total = {k + m + n} organismos")
    print("-" * 40)
    print()
    
    # Calcular probabilidades
    dominant_prob = calculate_dominant_probability(k, m, n)
    recessive_prob = calculate_recessive_probability(k, m, n)
    
    # Verificar se a soma é 1
    total_prob = dominant_prob + recessive_prob
    
    print("Resultados:")
    print("-" * 50)
    print(f"  Probabilidade de fenótipo dominante: {dominant_prob:.5f}")
    print(f"  Probabilidade de fenótipo recessivo: {recessive_prob:.5f}")
    print(f"  Soma das probabilidades:           {total_prob:.5f}")
    print("-" * 50)
    print()
    
    # Mostrar resultado no formato esperado
    print("Output no formato esperado:")
    print(f"{dominant_prob:.5f}")
    print()
    
    # Verificar com o resultado esperado
    expected_output = 0.78333
    difference = abs(dominant_prob - expected_output)
    print(f"Comparação com resultado esperado ({expected_output:.5f}):")
    print(f"  Diferença: {difference:.5f}")
    if difference < 0.00001:
        print("  ✓ Resultado correto!")
    else:
        print("  ✗ Resultado incorreto!")
    print()
    
    # Explicação detalhada
    print("Explicação:")
    print("-" * 60)
    print("  Fenótipo dominante ocorre quando descendente tem pelo menos")
    print("  um alelo dominante 'A':")
    print("  • AA: homozigoto dominante")
    print("  • Aa: heterozigoto (dominante)")
    print("  • aA: heterozigoto (dominante)")
    print()
    print("  Fenótipo recessivo só ocorre:")
    print("  • aa: homozigoto recessivo")
    print()
    print("  Cruzamentos que NUNCA produzem dominante:")
    print("  • aa x aa → 100% aa (recessivo)")
    print()
    print("  Cruzamentos que ÀS VEZES produzem recessivo:")
    print("  • Aa x Aa → 75% dominante, 25% recessivo")
    print("  • Aa x aa → 50% dominante, 50% recessivo")
    print("  • aa x Aa → 50% dominante, 50% recessivo")
    print()
    print("  Cruzamentos que SEMPRE produzem dominante:")
    print("  • AA x qualquer → 100% dominante")
    print("  • qualquer x AA → 100% dominante")
    print("-" * 60)
    print()
    
    # Calcular por combinação de pais
    print("Probabilidades por combinação de pais:")
    print("-" * 70)
    total = k + m + n
    combinations = [
        ("AA", "AA", k, 1.0),
        ("AA", "Aa", k * m, 1.0),
        ("AA", "aa", k * n, 1.0),
        ("Aa", "AA", m * k, 1.0),
        ("Aa", "Aa", m * (m - 1), 0.75),
        ("Aa", "aa", m * n, 0.50),
        ("aa", "AA", n * k, 1.0),
        ("aa", "Aa", n * m, 0.50),
        ("aa", "aa", n * (n - 1), 0.0),
    ]
    
    total_combos = total * (total - 1)
    
    for parent1, parent2, count, dom_prob in combinations:
        if count > 0:
            pair_prob = count / total_combos
            contribution = pair_prob * dom_prob
            marker = " ← nunca dominante" if dom_prob == 0.0 else ""
            print(f"  {parent1} x {parent2:2s} : {count:2d} combinações, "
                  f"P={pair_prob:.5f}, contribui {contribution:.5f}{marker}")
    
    print("-" * 70)
    print()
    
    print("=" * 70)

if __name__ == "__main__":
    main()
