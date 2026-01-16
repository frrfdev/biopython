#!/usr/bin/env python3
"""
Script para contar as bases nitrogenadas (A, C, G, T) em uma sequência de DNA usando Biopython.
"""

from Bio.Seq import Seq

# String de DNA original
dna_string = "TTCAACATAATCGCTCGTAGTCCGCCACAAACCCGGTCGCTGTTACACCAATAACCGTTGGACAAGAAAGCGCAATACTCGATGAAGGAATGCCTATAGAGCTGCGGCTTCTAAATTCATTCGTGAGTACCTTCGTTTACCCCATACTGGGTCTGCAGCGGTGCATGCCCTTGTCTAGCGCCTCTTGCGCTTACCAAGTAACAGCGCTTTGGGCAAGGAGCCCAGAAATAATTGGGACCAGCTATGTGAGGACTCATTCGGAATCCGTGGGTAGTTTAAGTACGTGTAGGCTCTATACACAATATACGAGCAAGGTGACACACGTATTCCCCGACCATGTGCTTGCATATGATGAAGGGGAACTAGTTCCGGACGAAAGAAATTAACCGACCGACCCACCATACGCATACGTAGGCCTCGGTCTCAGCATAGTATGGCGTGTCGAGAGCAGGGCAGCGATCCATAGGACTTGCCCAATAGCACTCTTGATCAAGTCATGTCAATGTACACTATGATCCATTCATAGCGACCCGTGGGCGTTGCAGGCTGGGAGCCCCTTTCCAGTTGCTGTTCCATATGGTTTGATTTGGTTTCTCCAACAGGAACGTAACGCAGATCCCAGAACGGGTGAGGCTAGCACGAAGTTTGCTGGTCACAAACCTGTCTAACGCCCGCAGTTGATCGGCCTTTTCCGTGAACACCGAGGTCCTACCAAGAGTAGACATATACTAGGAGTTTACTTCACTGCCAACAACCTTTTAAAAGGATCATACCTTGAAAGCACTTTACTAGCAGGCAAATCCGGGCGAAACTTCACTGGAACCGGCCCTCGAACAGAGTGTATAAGGGGTGGGCTTACTAACCCATATACGATTAGACTCAGAAAAAAGGGGTACCGAGATATACGTCATAGCTCGATGG"

def count_nitrogenous_bases(dna_sequence):
    """
    Conta quantas A, C, G e T existem na sequência de DNA usando Biopython.
    
    Args:
        dna_sequence: String contendo a sequência de DNA
        
    Returns:
        Tupla com as contagens de A, C, G, T na ordem
    """
    # Criar um objeto Seq do Biopython
    dna = Seq(dna_sequence)
    
    # Contar cada base nitrogenada
    count_a = dna.count('A')
    count_c = dna.count('C')
    count_g = dna.count('G')
    count_t = dna.count('T')
    
    return count_a, count_c, count_g, count_t

def main():
    """
    Função principal para executar a contagem de bases nitrogenadas.
    """
    print("=" * 60)
    print("CONTAGEM DE BASES NITROGENADAS COM BIOPYTHON")
    print("=" * 60)
    print()
    
    # Mostrar a sequência de DNA
    print("Sequência de DNA:")
    print(f"{dna_string}")
    print(f"Comprimento: {len(dna_string)} nucleotídeos")
    print()
    
    # Contar as bases nitrogenadas
    count_a, count_c, count_g, count_t = count_nitrogenous_bases(dna_string)
    
    # Mostrar resultados detalhados
    print("Contagem de Bases Nitrogenadas:")
    print("-" * 40)
    print(f"  Adenina (A):     {count_a:3d}")
    print(f"  Citosina (C):    {count_c:3d}")
    print(f"  Guanina (G):     {count_g:3d}")
    print(f"  Timina (T):      {count_t:3d}")
    print("-" * 40)
    print(f"  Total:           {count_a + count_c + count_g + count_t:3d}")
    print()
    
    # Mostrar resultado no formato esperado
    print("Output no formato esperado:")
    print(f"{count_a} {count_c} {count_g} {count_t}")
    print()
    
    # Calcular conteúdo GC (porcentagem de G + C)
    gc_content = ((count_g + count_c) / len(dna_string)) * 100
    print(f"Conteúdo GC: {gc_content:.2f}%")
    print()
    
    print("=" * 60)

if __name__ == "__main__":
    main()