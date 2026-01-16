#!/usr/bin/env python3
"""
Script para traduzir RNA em proteína usando Biopython.

O Biopython já tem a tabela de códons embutida no método translate(),
não precisamos definir a tabela manualmente.
"""

from Bio.Seq import Seq

def translate_rna_to_protein(rna_string):
    """
    Traduz uma string de RNA em proteína usando Biopython.
    
    Args:
        rna_string: String contendo a sequência de RNA
        
    Returns:
        String de aminoácidos (proteína)
    """
    # Criar objeto Seq com o RNA
    rna_seq = Seq(rna_string)
    
    # Traduzir usando o método translate() do Biopython
    # to_stop=True para parar no primeiro códon de parada
    protein = rna_seq.translate(to_stop=True)
    
    return str(protein)

def main():
    """
    Função principal para executar a tradução de RNA para proteína.
    """
    print("=" * 70)
    print("TRADUÇÃO DE RNA PARA PROTEÍNA (USANDO BIOPYTHON)")
    print("=" * 70)
    print()
    
    # Exemplo do dataset
    rna_string = "AUGGCCAUGGCGCCCAGAACUGAGAUCAAUAGUACCCGUAUUAACGGGUGA"
    
    print("Dataset de exemplo:")
    print("-" * 60)
    print(f"  RNA: {rna_string}")
    print(f"  Comprimento: {len(rna_string)} nucleotídeos")
    print("-" * 60)
    print()
    
    # Traduzir usando Biopython
    protein = translate_rna_to_protein(rna_string)
    
    print("Resultado da tradução:")
    print("-" * 40)
    print(f"  Proteína: {protein}")
    print("-" * 40)
    print()
    
    # Verificar com o resultado esperado
    expected_output = "MAMAPRTEINSTRING"
    print("Comparação com resultado esperado:")
    print("-" * 50)
    print(f"  Esperado: {expected_output}")
    print(f"  Obtido:  {protein}")
    if protein == expected_output:
        print("  ✓ Resultado correto!")
    else:
        print("  ✗ Resultado incorreto!")
    print("-" * 50)
    print()
    
    # Explicação do processo
    print("Sobre a tradução com Biopython:")
    print("-" * 60)
    print("  Como o Biopython funciona:")
    print("  1. Criar objeto Seq: Seq(rna_string)")
    print("  2. Usar método translate(): .translate(to_stop=True)")
    print("  3. O Biopython usa a tabela de códons padrão")
    print()
    print("  Parâmetros importantes:")
    print("  • to_stop=True: Para no primeiro códon de parada")
    print("  • A Biopython reconhece automaticamente RNA vs DNA")
    print("  • Tabela de códons Universal Standard é usada")
    print()
    print("  Códons de parada reconhecidos:")
    print("  • UAA, UAG, UGA")
    print()
    print("  Códon de início:")
    print("  • AUG: Metionina (também inicia a tradução)")
    print("-" * 60)
    print()
    
    # Exemplo adicional
    print("Exemplo adicional:")
    print("-" * 50)
    rna_example = "AUGUACUUUUUCCGAAGGGCAUG"
    protein_example = translate_rna_to_protein(rna_example)
    print(f"  RNA: {rna_example}")
    print(f"  Proteína: {protein_example}")
    print("-" * 50)
    print()
    
    # Aminoácidos codificados
    print("Aminoácidos na proteína:")
    print("-" * 40)
    from collections import Counter
    aa_counts = Counter(protein)
    for aa, count in sorted(aa_counts.items()):
        print(f"  {aa}: {count}")
    print("-" * 40)
    print()
    
    print("=" * 70)

if __name__ == "__main__":
    main()
