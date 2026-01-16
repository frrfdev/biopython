#!/usr/bin/env python3
"""
Script para transcrever DNA em RNA usando Biopython.
Na transcrição, a Timina (T) é substituída pela Uracila (U).
"""

from Bio.Seq import Seq

# Exemplo de entrada (DNA)
dna_string = "TGCTCGAATTCAATGCGCTGCGACCCGTCCTACCTCCTGTAAATCGAACAAGGTAATGTCCAACTAACGGGGGGCAGGCTTGGGTATAACTTTACGAGGGTACACGACATTTTGCCCGGGCGGGATCAATTACCTGTAAATGTAAAGTGCTCTACATGACCAACATTGTTGAGCAGATCAGGCGTTACCGACGGCTTCTCTTTTTGGCATTGGGCCGAAGTTAAGCGGGCAGCCAGAGCGAAGATTTTGCACCAATTGTCGCATCACCGGGCATTCCCGTTCGAGTCATCTGCCACAGAAAGGAGCACAGTGACCTACTACCCCCGCTTTCTAGTGCAGGTTTTACGGATTTAACCGTAGCGCCGTCCGTCCCGTGCCTTACTGTTTTTCTTCCCCCGAAGACTGCACAGTATCTTTTGAGGGAAGCCTTGTGTCATCAGATGCCACGTATGGCTCCGCCGAACAGATGCATAGTTACCTAACCGGATACTTCGTAGTGTTGGGTAGAATTTCTCGCTGTGCACCCGTGACAGAGCTGATAACGCTACATGATCACCGGCCGGCACCGGGTTAACAAGCGCATAGACATTGTGTGGTCTACCTCACCAAACACAATTGAGAGACGGCAGGTGAAAAGTGCTTCAACTTCTATTATTGATTCCCTGCACTAAGTTTCACAGGAGGGTAACTCTTCCGAATTGGGGGTAACCGGTGCGTCGCGGCCCTAAGTGGGGAAGTGGGCCGCATTCGGGCGCTGACTTGGCGTCGAGACTAGTACTAAAACTGTCTCACGGAAGACGATGTGACAGAGTGAAAGGGTGTTCGAACGGTCTCGGAAGCAGTTCCCATCGCACGCAGTGCCGAAACACCAGGTCGACGGAGCACGCTACGACTCCACCCAGAGCCCAATCTCCGAAACTGGAGTTTCACTGGGCTAACT"

def transcribe_dna_to_rna(dna_sequence):
    """
    Transcreve uma sequência de DNA para RNA usando Biopython.
    
    Args:
        dna_sequence: String contendo a sequência de DNA
        
    Returns:
        Sequência de RNA transcrita (T → U)
    """
    # Criar um objeto Seq do Biopython
    dna = Seq(dna_sequence)
    
    # Transcrever DNA para RNA usando o método transcribe()
    rna = dna.transcribe()
    
    return rna

def main():
    """
    Função principal para executar a transcrição de DNA para RNA.
    """
    print("=" * 70)
    print("TRANSCRIÇÃO DE DNA PARA RNA USANDO BIOPYTHON")
    print("=" * 70)
    print()
    
    # Mostrar a sequência original de DNA
    print("Sequência original de DNA:")
    print(f"  {dna_string}")
    print()
    
    # Transcrever para RNA
    rna_sequence = transcribe_dna_to_rna(dna_string)
    
    # Mostrar a sequência de RNA
    print("Sequência transcrita para RNA:")
    print(f"  {rna_sequence}")
    print()
    
    # Mostrar as alterações
    print("Alterações na transcrição:")
    print("-" * 40)
    print("  Timina (T) → Uracila (U)")
    print("  Adenina (A) → Adenina (A)")
    print("  Citosina (C) → Citosina (C)")
    print("  Guanina (G) → Guanina (G)")
    print("-" * 40)
    print()
    
    # Mostrar output no formato esperado
    print("Output no formato esperado:")
    print(f"{rna_sequence}")
    print()
    
    # Mostrar estatísticas
    print("Estatísticas:")
    print("-" * 30)
    print(f"  Comprimento do DNA: {len(dna_string)} nucleotídeos")
    print(f"  Comprimento do RNA: {len(rna_sequence)} nucleotídeos")
    print(f"  Número de Timinas (T): {dna_string.count('T')}")
    print(f"  Número de Uracilas (U): {str(rna_sequence).count('U')}")
    print()
    
    # Mostrar comparação lado a lado
    print("Comparação DNA ↔ RNA:")
    print("-" * 50)
    print("  DNA:  G A T G G A A C T T G A C T A C G T A A A T T")
    print(f"  RNA:  {rna_sequence}")
    print("-" * 50)
    
    # Outra opção: transcrever de volta para DNA (reverse transcription)
    dna_back = rna_sequence.back_transcribe()
    print()
    print("Transcrição reversa (RNA → DNA):")
    print(f"  {dna_back}")
    print()
    
    print("=" * 70)

if __name__ == "__main__":
    main()