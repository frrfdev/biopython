#!/usr/bin/env python3
"""
Script para calcular a distância de Hamming entre duas strings de DNA.

A distância de Hamming dH(s,t) é o número de símbolos correspondentes
que diferem entre as strings s e t de mesmo comprimento.
"""

def calculate_hamming_distance(s, t):
    """
    Calcula a distância de Hamming entre duas strings.
    
    Args:
        s: Primeira string de DNA
        t: Segunda string de DNA
        
    Returns:
        Distância de Hamming (número de posições que diferem)
        
    Raises:
        ValueError: Se as strings tiverem comprimentos diferentes
    """
    # Verificar se as strings têm o mesmo comprimento
    if len(s) != len(t):
        raise ValueError(f"As strings devem ter o mesmo comprimento! "
                       f"len(s) = {len(s)}, len(t) = {len(t)}")
    
    # Calcular a distância de Hamming
    # Contar o número de posições onde as strings diferem
    hamming_distance = sum(1 for a, b in zip(s, t) if a != b)
    
    return hamming_distance

def calculate_hamming_distance_with_details(s, t):
    """
    Calcula a distância de Hamming e mostra detalhes das diferenças.
    
    Args:
        s: Primeira string de DNA
        t: Segunda string de DNA
        
    Returns:
        Tupla (distância, lista de posições onde diferem, strings anotadas)
    """
    # Verificar comprimento
    if len(s) != len(t):
        raise ValueError(f"As strings devem ter o mesmo comprimento!")
    
    # Encontrar posições onde diferem
    differences = []
    annotated_s = []
    annotated_t = []
    
    for i, (a, b) in enumerate(zip(s, t)):
        if a != b:
            differences.append(i)
            annotated_s.append(f"[{a}]")
            annotated_t.append(f"[{b}]")
        else:
            annotated_s.append(f" {a} ")
            annotated_t.append(f" {b} ")
    
    hamming_distance = len(differences)
    
    return hamming_distance, differences, annotated_s, annotated_t

def main():
    """
    Função principal para executar o cálculo da distância de Hamming.
    """
    print("=" * 70)
    print("DISTÂNCIA DE HAMMING ENTRE STRINGS DE DNA")
    print("=" * 70)
    print()
    
    # Exemplo do dataset
    s = "ATTCCAAAGATTCCGCCGTGCAAATGAGTCCGAAAGCGCGGCGCACCATGGAGCTGAAATCGAGACTACAGGTGCTGTTTAAAAGATAGGCTTCCAGGAGGCCTGTTACGACGGTGCAAGATTATGTGGCTGTGCGTAGTCCCAGCTTACGGTCCAACTGCGAAATTTGAAATGACGCTATGTTTAGAAGAGTGGGACTTCCGGTCTTCCCCGTAGATCTGTCTCTGATTCTGTCAGTGTAGATACGTTATGGGTTGGGTGCTAGAAGGTTGATGGCTATTTATGTAACGAGTATTTGGGGCCGGCTTCGGTAGTTACACCATGCTTTTGTTTAGATTCTGTTTACTCCTTTCAAAATATGAGTCGACAAATCGCTCACGGCTGTTATGGCATCTTTAACAGAGACTGCGAGCCCGTAATAATGAGGTGAAGGCGGTATCCAGTTTTCTGAAACCGTGGTCATATACAAAGCATCAGCTAGGCAACCCCTCTATCGAGGCGTGCTTGCATATCCGCGGCGACGACATCGCGGGGCCTCAGAATAGGAGTAAGCACTCAGATCTTGTAATTCTACCCAACCGTATGAGCGATCACGGTAGCGAACCTGGAGCATTCTTTAACTGTTTACGCGGAAAGAGTGGGACGACAGCTGAACCTGGAGATTAGCCTGCGAGTCGGCGGAGATCATATACATCGTGTAGATCCGATGCCAGAACCTCAACTTTGGTCCATGAAGGTGCGCACGTCGCTAACGTTAGATACTCCCACACATTGGCTAGCGTCAGTAACCCGTTACGCATGCTTGGGAGAGCACACGATTTCGGCATGCGGTTTGTCTCAAGAGGCCAGTCCCCGTCCTACAACATGGAACATAAAGGTTCGCAATAGAAAAAGTTACGAACCACGTTGAGTAGGAATAGGCTTCGCGTATAATTCA"
    t = "TTGCTAGCGTCGTACCTGTGACACTTTGTCTGACAGCTCGCCGCAGCCGGTAGGTAAAGTCCTGGCTACAGGTACTGCCAAAAACACTAGCACACGCGATGAACAATACGACAGTGCGCAGTTAATCGTCTATTTGATGTCCCTACATGCATTTAAACAGCTTAATGTGAGTTGAAACGTTTGTACGAAAAATGTAACTTCGCGACGGTCCTTTCACGGCGAGGGGTGTCCTGACAATCCTTGTACATCCTCGCCGCGGGTGGTATCTGTGGCTGGCGATTGATGTAAGCGTCCCTATCCGAGGGGTTATGCTGCGATAACTTCCCTGGGTTTAGAACGGAGCTGCAGCGGTCATCATGTAAATGTAGAGTTTGAACATCGCTGGTTATGTCATCTAAAATTCGACTGTGTGCGAGTTGTAGTACGTCGACCGCGGTATAAAGATTTCCAGAATGGTATCTATATGTGCAGAGTCTGTCGGGTATCTTCGCTGGGGAGAGCTCCTAGTGTGTCATGGTTGACAGGAATAACGCGCCTCAGACTTATGATCAGAGCTTCGAGGTATCATTGACTACGCTCGGTAAGAGACATCGCCTAAGAGAACGGTGGCATTATTGTCTCGCTTCGGGGATAGTGAGAACCCCTGATCAACGGACTATAAGAACGGCTTCACGGCGACGCCGTTCCCTGGTGTTGTCTTATTACGAAGCCACACGGAAACCCCTGGTCTGGGAGGCTTGTCACATCACCACTGATAGAATGTCGCGCGTATCGAGTTCCCAGGGTCGTATGGTATTGGTGCTTTAGCGTGCTGACAAAATCTTGCTGGCGTACGTGTTCAATGCCGAGGCCCTGCCGCGTATCATGTCCGCTATAGGTTCGAACACAAGCCAGAGCCGTACCGGGTTGTCTACGAGTAGGCCTCTAGAAATCTCCA"
    
    print("Dataset de exemplo:")
    print("-" * 40)
    print(f"  s = {s}")
    print(f"  t = {t}")
    print("-" * 40)
    print()
    
    # Calcular distância de Hamming
    distance, diff_positions, annotated_s, annotated_t = calculate_hamming_distance_with_details(s, t)
    
    # Mostrar comparação detalhada
    print("Comparação detalhada:")
    print("-" * 60)
    print(f"  s = {''.join(annotated_s)}")
    print(f"  t = {''.join(annotated_t)}")
    print("      " + " ".join([f"{i:2d}" for i in range(len(s))]))
    print("-" * 60)
    print()
    
    # Mostrar posições onde diferem
    print("Posições onde as strings diferem:")
    print("-" * 40)
    for pos in diff_positions:
        print(f"  Posição {pos:2d}: s[{pos}] = '{s[pos]}' vs t[{pos}] = '{t[pos]}'")
    print("-" * 40)
    print()
    
    # Mostrar resultado
    print("Resultado:")
    print("-" * 30)
    print(f"  Distância de Hamming: {distance}")
    print("-" * 30)
    print()
    
    # Verificar com o resultado esperado
    expected_output = 7
    if distance == expected_output:
        print(f"✓ Resultado correto! (esperado: {expected_output})")
    else:
        print(f"✗ Resultado incorreto! (esperado: {expected_output})")
    print()
    
    # Explicação da distância de Hamming
    print("Sobre a distância de Hamming:")
    print("-" * 50)
    print("  Definição:")
    print("  dH(s,t) = número de posições onde s[i] ≠ t[i]")
    print()
    print("  Propriedades:")
    print("  • dH(s,t) ≥ 0 (não negativa)")
    print("  • dH(s,t) = dH(t,s) (simétrica)")
    print("  • dH(s,s) = 0 (identidade)")
    print("  • dH(s,t) ≤ max(len(s), len(t))")
    print()
    print("  Aplicações:")
    print("  • Comparação de sequências de DNA")
    print("  • Detecção de mutações")
    print("  • Códigos de correção de erro")
    print("  • Bioinformática e genética")
    print("-" * 50)
    print()
    
    # Exemplo adicional
    print("Exemplo adicional:")
    print("-" * 50)
    s2 = "GGGCCGTTGGT"
    t2 = "AGACCGTTGCA"
    
    distance2 = calculate_hamming_distance(s2, t2)
    print(f"  s = {s2}")
    print(f"  t = {t2}")
    print(f"  dH(s,t) = {distance2}")
    print("-" * 50)
    print()
    
    # Estatísticas
    print("Estatísticas:")
    print("-" * 40)
    print(f"  Comprimento das strings: {len(s)} nucleotídeos")
    print(f"  Número de diferenças: {distance}")
    print(f"  Porcentagem de similaridade: {(1 - distance/len(s))*100:.2f}%")
    print(f"  Porcentagem de diferença: {(distance/len(s))*100:.2f}%")
    print("-" * 40)
    print()
    
    print("=" * 70)

if __name__ == "__main__":
    main()
