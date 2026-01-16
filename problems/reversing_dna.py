#!/usr/bin/env python3
"""
Script para fazer a reversão do DNA (complemento reverso) usando Biopython.
O complemento reverso inverte a sequência e troca as bases:
- A ↔ T (Adenina ↔ Timina)
- C ↔ G (Citosina ↔ Guanina)
"""

from Bio.Seq import Seq

# Exemplo de entrada (DNA)
# DNA:   AAAACCCGGT
# Output esperado: ACCGGGTTTT
dna_string = "TCCGTATGGGACCGACTAGCGCGGTTCTCCCAGGACCGAAGTATGGTCCTGTGCTGCTACCCTTAGACGAAACCAGCCTTCATCACCAGTTCCTAAAGCGACATGGGAGACTACGCTACTGTGGCGCCGACACAGTCTCAGATACGGGTATGCAAGGCCGTCTGCTTCTAAATTTACCTGGAGCTCCCACCTAACTGATCTCGGTAAAGGTGTACCCTGCTACATCGGAAAGTAGCATGGAGTCCGGTGGTACGTAGTGCGAGCACGACCTTCCGATAGTGTGGGCCCGAGTACACGGGGTCGTTAACTAGGAATGATGGTGTTTAGATTTTGGGCAAATGCACTCAACTAGCTGGACTTTAACGAGCCTGCCTTAGGCGTCTGAGGTTCAGTTCAGGCCGTTCATTGCCACCAGGTTTTAGCTCCACTCTCCAGATGTGGGCAATAGTCCCAGTGGTGAACGAGCTAGACCTTCAGGGAGCATTAGTCGTAATAGAAGGCATACATCCAAGACGTCATTGGTCGCCTTAAATATGAGGAACAACTCGTATCAAGAGGCGTGTCTGAGTAAATGGTTACTAGACCCCGACCCTGCTCGTCTGACCCAGTTTCTCGTCATATTGGTGAGTCTATGGGGCACTCACTTACGCGGTAGTGATTAGAAAACGCGCAAAGTCTCAAACCTAATTGCTGCTACTATTCAAACCGAGGAATTACCCATAGACCACAAGGTAAAGCTGCATTGTGTGTGCCTCGGTAACCACTCGCAGCCACCATTTTCCAAAGGTGTTCAGTTTTGCACGTAGTATCACTTTCATGGACCCTTATCGTGCGCGTATGACGGGTATTTACTGCTCTCTCTTTGTTCAGCGATAGCACACCTCTGATGTAAAAAGCGGAGTAACTG"

def reverse_complement_dna(dna_sequence):
    """
    Faz o complemento reverso de uma sequência de DNA usando Biopython.
    
    Args:
        dna_sequence: String contendo a sequência de DNA
        
    Returns:
        Sequência de DNA complementada e reversa
    """
    # Criar um objeto Seq do Biopython
    dna = Seq(dna_sequence)
    
    # Fazer o complemento reverso usando o método reverse_complement()
    rc_dna = dna.reverse_complement()
    
    return rc_dna

def main():
    """
    Função principal para executar o complemento reverso do DNA.
    """
    print("=" * 70)
    print("COMPLEMENTO REVERSO DO DNA USANDO BIOPYTHON")
    print("=" * 70)
    print()
    
    # Mostrar a sequência original de DNA
    print("Sequência original de DNA (5' → 3'):")
    print(f"  {dna_string}")
    print()
    
    # Fazer o complemento reverso
    rc_sequence = reverse_complement_dna(dna_string)
    
    # Mostrar o complemento reverso
    print("Complemento reverso (3' → 5'):")
    print(f"  {rc_sequence}")
    print()
    
    # Mostrar as transformações passo a passo
    print("Transformações passo a passo:")
    print("-" * 50)
    
    # Passo 1: Mostrar o complemento
    dna_seq = Seq(dna_string)
    complement = dna_seq.complement()
    print(f"  1. Original:      {dna_string}")
    print(f"     (5' → 3')")
    print()
    print(f"  2. Complemento:   {complement}")
    print(f"     (3' ← 5')")
    print(f"     A ↔ T, C ↔ G")
    print()
    print(f"  3. Reverso:       {rc_sequence}")
    print(f"     (5' → 3')")
    print(f"     Sequência invertida")
    print("-" * 50)
    print()
    
    # Mostrar output no formato esperado
    print("Output no formato esperado:")
    print(f"{rc_sequence}")
    print()
    
    # Mostrar as regras de pareamento
    print("Regras de pareamento de bases:")
    print("-" * 40)
    print("  Adenina (A)  ↔  Timina (T)")
    print("  Citosina (C) ↔  Guanina (G)")
    print("-" * 40)
    print()
    
    # Mostrar exemplo visual do pareamento
    print("Exemplo visual do pareamento:")
    print("-" * 50)
    print(f"  5'  {dna_string}  3'")
    print(f"      ||||||||||")
    print(f"  3'  {complement}  5'")
    print()
    print(f"  5'  {rc_sequence}  3'  ← Complemento reverso")
    print("-" * 50)
    print()
    
    # Mostrar estatísticas
    print("Estatísticas:")
    print("-" * 30)
    print(f"  Comprimento do DNA original: {len(dna_string)} nucleotídeos")
    print(f"  Comprimento do complemento reverso: {len(rc_sequence)} nucleotídeos")
    print(f"  Número de As: {dna_string.count('A')}")
    print(f"  Número de Ts: {dna_string.count('T')}")
    print(f"  Número de Cs: {dna_string.count('C')}")
    print(f"  Número de Gs: {dna_string.count('G')}")
    print()
    
    # Verificar se o complemento reverso é realmente o inverso do complemento
    if str(complement[::-1]) == str(rc_sequence):
        print("✓ Verificação: Complemento reverso está correto!")
        print("  (complemento[::-1] == reverse_complement())")
    else:
        print("✗ Algo deu errado na verificação!")
    print()
    
    # Outra verificação: fazer o complemento reverso duas vezes deve retornar o original
    rc_twice = Seq(rc_sequence).reverse_complement()
    if str(rc_twice) == dna_string:
        print("✓ Verificação dupla: Aplicando complemento reverso duas vezes")
        print("  retorna a sequência original!")
    else:
        print("✗ A verificação dupla falhou!")
    print()
    
    print("=" * 70)

if __name__ == "__main__":
    main()
