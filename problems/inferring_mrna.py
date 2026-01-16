#!/usr/bin/env python3
"""
Script para calcular o número de diferentes strings de RNA que podem ser
traduzidas para uma proteína, considerando a redundância do código genético.

O código genético é redundante: cada aminoácido pode ser codificado por
múltiplos códons diferentes. Precisamos multiplicar o número de
códons possíveis para cada aminoácido na proteína.
"""

# Tabela de códons por aminoácido (redundância do código genético)
CODONS_PER_AMINO_ACID = {
    'M': 1,  # Metionina: AUG
    'W': 1,  # Triptofano: UGG
    'C': 2,  # Cisteína: UGU, UGC
    'D': 2,  # Ácido aspártico: GAU, GAC
    'E': 2,  # Ácido glutâmico: GAA, GAG
    'F': 2,  # Fenilalanina: UUU, UUC
    'H': 2,  # Histidina: CAU, CAC
    'K': 2,  # Lisina: AAA, AAG
    'I': 3,  # Isoleucina: AUU, AUC, AUA
    'L': 6,  # Leucina: UUA, UUG, CUU, CUC, CUA, CUG
    'N': 2,  # Asparagina: AAU, AAC
    'P': 4,  # Prolina: CCU, CCC, CCA, CCG
    'Q': 2,  # Glutamina: CAA, CAG
    'R': 6,  # Arginina: CGU, CGC, CGA, CGG, AGA, AGG
    'S': 6,  # Serina: UCU, UCC, UCA, UCG, AGU, AGC
    'T': 4,  # Treonina: ACU, ACC, ACA, ACG
    'V': 4,  # Valina: GUU, GUC, GUA, GUG
    'Y': 2,  # Tirosina: UAU, UAC
    'A': 4,  # Alanina: GCU, GCC, GCA, GCG
    'G': 4,  # Glicina: GGU, GGC, GGA, GGG
}

# Códons de parada
STOP_CODONS = 3  # UAA, UAG, UGA

def count_rna_possibilities(protein_string, modulo=1000000):
    """
    Calcula o número de diferentes strings de RNA que podem ser traduzidas
    para a proteína dada.
    
    Args:
        protein_string: String de aminoácidos (proteína)
        modulo: Módulo para evitar overflow (padrão: 1000000)
        
    Returns:
        Número de strings de RNA possíveis (mod modulo)
    """
    total_possibilities = 1
    
    # Para cada aminoácido na proteína
    for aa in protein_string:
        # Verificar se o aminoácido existe na tabela
        if aa in CODONS_PER_AMINO_ACID:
            # Multiplicar pelo número de códons possíveis
            total_possibilities *= CODONS_PER_AMINO_ACID[aa]
        else:
            raise ValueError(f"Aminoácido inválido: {aa}")
    
    # Multiplicar pelo número de códons de parada possíveis
    total_possibilities *= STOP_CODONS
    
    # Aplicar o módulo
    return total_possibilities % modulo

def count_rna_possibilities_with_details(protein_string, modulo=1000000):
    """
    Calcula e mostra detalhes do cálculo.
    
    Args:
        protein_string: String de aminoácidos (proteína)
        modulo: Módulo para evitar overflow
        
    Returns:
        Tupla (total_possibilities, detalhes)
    """
    details = []
    total_possibilities = 1
    
    print("\nCálculo detalhado:")
    print("-" * 70)
    
    for i, aa in enumerate(protein_string):
        codon_count = CODONS_PER_AMINO_ACID.get(aa, 0)
        details.append((aa, codon_count, total_possibilities))
        
        print(f"  Posição {i+1:2d}: {aa} → {codon_count} códon(s) possível(is)")
        
        # Multiplicar
        total_possibilities *= codon_count
    
    # Multiplicar pelos códons de parada
    print(f"  Parada:    → {STOP_CODONS} códon(s) possível(is)")
    total_possibilities *= STOP_CODONS
    
    # Aplicar módulo
    result = total_possibilities % modulo
    
    print("-" * 70)
    print(f"  Total de combinações (antes do módulo): {total_possibilities}")
    print(f"  Total (mod {modulo}): {result}")
    print("-" * 70)
    
    return result, details

def get_codon_list_for_aa(amino_acid):
    """
    Retorna a lista de códons que codificam um aminoácido.
    
    Args:
        amino_acid: Letra do aminoácido
        
    Returns:
        Lista de códons RNA
    """
    from Bio.Seq import Seq
    
    # Tentar cada códon possível e verificar se traduz para o AA
    codons = []
    nucleotides = ['A', 'U', 'C', 'G']
    
    for a in nucleotides:
        for u in nucleotides:
            for g in nucleotides:
                codon = a + u + g
                translated = Seq(codon).translate()
                if str(translated) == amino_acid:
                    codons.append(codon)
    
    return codons

def verify_with_biopython(protein_string, rna_sample):
    """
    Verifica se uma string de RNA traduz para a proteína usando Biopython.
    
    Args:
        protein_string: Proteína esperada
        rna_sample: String de RNA para testar
        
    Returns:
        True se traduzir corretamente, False caso contrário
    """
    from Bio.Seq import Seq
    translated = str(Seq(rna_sample).translate(to_stop=True))
    return translated == protein_string

def main():
    """
    Função principal para executar o cálculo.
    """
    print("=" * 70)
    print("NÚMERO DE STRINGS DE RNA POSSÍVEIS PARA UMA PROTEÍNA")
    print("=" * 70)
    print()
    
    # Exemplo de proteína
    protein_string = "MCMKQNYNFDVYDTLLPCAVCKFFMGHCITLDQNMRGHPSDIPQHSNSMRFYYICNWKPKQPHCHQQLHTHNTFKGGCPHPLARVGQILAEPWTTLNINRPFPDQTIVWWYEYTQAEAWRWQKYYCQDSVWRQCITEKGCWPFQTNFMARWMVNHPIMIAMETGQFFSTCFSDWYWGNETIVSGKGYRENQMEGKMGTWQNMVCPEHSRETCAQFGVVQCFYHVLRKMNDHHMNQCQFLTDYQLRNVGMIKFSNSVWNFQLCIAPHGHLLGCFTPDNLRYPHGTENASNFPQPLRQIANKCRDCEIYRASRKCLCIIYFTPLFIRGYCREVTLWDWSHNHHLNPSGKGDVSGMQQYVHNVLMQVDGWIAPPCAGVYNSQYQWKQEWKGMFAMYLHDVHAGDMPPLVRYLQQNDCRGNSPPHNCYPVHHPQDLEEDVPYGRTLDVWGLDQAGSQGWGPDKVAVYRIGKLRLKKKFKTQAYGRIKHQPFSQCSFDHGHLFCESYAYDHCQIALSFKNDYGYLKQKWFQKFSVVRICYCYKKKGLGSHNRQTHFYVVMLDCKSFGYLTYPLFTQFWPTQHWVEGILTPDVKTGLMYNPVWKERSPEQCPAMMWKKPAISVRYGDNRVGFFDLMWTHPYGPQEVTNHWFLSHLDDKCLNKDKHGLDYERHVIGEQWDSHNCMAFQWLTLDCCQKWRFMEFLHMYWKHMQPETRVCSEIHHHSDLAMPYCHSMWYPPRLNFGRLDARMLLWHRITTLIPVVMRVPADHHFPVCKVPFWIVTELRHFKPHNGQEFCHGDGVAMLIAIQFCPHGVWFCMMAEDWAIPRIWESCNNFARFHLDRQWLECVQNYGCKSMNAASWIEWHYSFIDHMCWCGGQWILLMETANIQDCCYANEGGKIDFYSCPRNSKQCGTRNNVTWFGQIPARKQTVDLRGMSCRDWFYMEECLCSSLCCGYTLCFKRVFNKYIILLVDIVYLKCRMDVQSDKRMTRQNYECKYQEIGLQLP"
    
    print("Dataset de exemplo:")
    print("-" * 50)
    print(f"  Proteína: {protein_string}")
    print(f"  Comprimento: {len(protein_string)} aminoácidos")
    print("-" * 50)
    print()
    
    # Calcular o número de possibilidades
    result = count_rna_possibilities(protein_string)
    
    print("\nResultado:")
    print("-" * 40)
    print(f"  Total de RNAs possíveis: {result}")
    print("-" * 40)
    print()
    
    # Mostrar detalhes
    count_rna_possibilities_with_details(protein_string)
    
    # Explicação do conceito
    print("\nSobre a redundância do código genético:")
    print("-" * 60)
    print("  O código genético é redundante:")
    print("  • Alguns aminoácidos são codificados por 1 códon (M, W)")
    print("  • Alguns são codificados por 2 códons (C, D, E, F, H, K, N, Q, Y)")
    print("  • Alguns são codificados por 3 códons (I)")
    print("  • Alguns são codificados por 4 códons (P, T, V)")
    print("  • Alguns são codificados por 6 códons (L, R, S)")
    print()
    print("  Para calcular o total de RNAs possíveis:")
    print("  1. Para cada aminoácido na proteína, multiplicar pelo # de códons")
    print("  2. Multiplicar pelo # de códons de parada (3)")
    print("  3. Aplicar o módulo para evitar overflow")
    print()
    print("  Exemplo para 'MA':")
    print("    M (1 códon) × A (4 códons) × Stop (3 códons)")
    print("    = 1 × 4 × 3 = 12 RNAs possíveis")
    print("-" * 60)
    print()
    
    # Exemplo com Biopython
    print("Verificação com Biopython:")
    print("-" * 60)
    
    from Bio.Seq import Seq
    
    # Mostrar códons para cada aminoácido
    for aa in protein_string:
        codons = get_codon_list_for_aa(aa)
    
    # Testar algumas combinações
    test_rnas = [
        "AUG" + "GCU" + "UAA",  # Uma das 12 possibilidades
        "AUG" + "GCC" + "UGA",
        "AUG" + "GCA" + "UAG",
    ]
    
    print("\n  Exemplos de RNAs válidos:")
    for rna in test_rnas:
        valid = verify_with_biopython(protein_string, rna)
        status = "✓" if valid else "✗"
        print(f"  {status} {rna} → {str(Seq(rna).translate(to_stop=True))}")
    
    print("-" * 60)
    print()
    
    # Tabela completa de redundância
    print("Tabela completa de redundância:")
    print("-" * 70)
    print("  AA  # Códons  Descrição")
    print("  " + "-" * 58)
    for aa in sorted(CODONS_PER_AMINO_ACID.keys()):
        count = CODONS_PER_AMINO_ACID[aa]
        desc = {
            1: "único códon",
            2: "2 códons",
            3: "3 códons",
            4: "4 códons",
            6: "6 códons",
        }[count]
        print(f"  {aa:2s}  {count:2d}      {desc}")
    print("  --   3         Códons de parada (UAA, UAG, UGA)")
    print("-" * 70)
    print()
    
    print("=" * 70)

if __name__ == "__main__":
    main()
