#!/usr/bin/env python3
"""
Script simples para demonstrar como criar uma adenina usando Biopython.
"""

from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

def criar_adenina():
    """
    Cria uma adenina (nucleotídeo A) usando Biopython.
    
    Adenina é uma das quatro bases nitrogenadas do DNA/RNA:
    - A (Adenina)
    - T (Timina) - apenas DNA
    - C (Citocina)
    - G (Guanina)
    - U (Uracila) - apenas RNA
    """
    
    # Criar uma sequência de DNA contendo apenas adenina
    adenina_dna = Seq("A")
    
    # Criar uma sequência de RNA contendo apenas adenina
    adenina_rna = Seq("A")
    
    print("=" * 50)
    print("DEMONSTRAÇÃO: Criando Adenina com Biopython")
    print("=" * 50)
    print()
    
    # Mostrar informações sobre a adenina do DNA
    print("1. ADENINA NO DNA:")
    print("-" * 30)
    print(f"   Sequência: {adenina_dna}")
    print(f"   Complementar: {adenina_dna.complement()}")
    print(f"   Complementar Reversa: {adenina_dna.reverse_complement()}")
    print()
    
    # Mostrar informações sobre a adenina do RNA
    print("2. ADENINA NO RNA:")
    print("-" * 30)
    print(f"   Sequência: {adenina_rna}")
    print(f"   Complementar: {adenina_rna.complement()}")
    print(f"   Transcrever de RNA para DNA: {adenina_rna.back_transcribe()}")
    print()
    
    # Criar um exemplo com uma molécula de DNA contendo adeninas
    print("3. EXEMPLO: MOLÉCULA DE DNA COM ADENINAS:")
    print("-" * 50)
    dna_com_adeninas = Seq("AAATTT")
    print(f"   Sequência original: {dna_com_adeninas}")
    print(f"   Complementar: {dna_com_adeninas.complement()}")
    print(f"   Complementar reversa: {dna_com_adeninas.reverse_complement()}")
    print(f"   Transcrição para RNA: {dna_com_adeninas.transcribe()}")
    print(f"   Tradução para proteína: {dna_com_adeninas.translate()}")
    print()
    
    # Criar um SeqRecord para armazenar metadados
    print("4. SEQRECORD COM METADADOS:")
    print("-" * 40)
    adenina_record = SeqRecord(
        Seq("A"),
        id="adenina_001",
        name="Adenina",
        description="Nucleotídeo de adenina - base nitrogenada do DNA/RNA"
    )
    print(f"   ID: {adenina_record.id}")
    print(f"   Nome: {adenina_record.name}")
    print(f"   Descrição: {adenina_record.description}")
    print(f"   Sequência: {adenina_record.seq}")
    print()
    
    # Informações sobre a estrutura da adenina
    print("5. INFORMAÇÕES SOBRE ADENINA:")
    print("-" * 45)
    print("   • Símbolo: A")
    print("   • Peso Molecular: 135.13 g/mol")
    print("   • Fórmula Química: C5H5N5")
    print("   • Tipo: Purina")
    print("   • Pareamento: Timina (DNA) e Uracila (RNA)")
    print("   • Ligações de hidrogênio: 2")
    print()
    
    print("=" * 50)
    print("Demonstração concluída com sucesso!")
    print("=" * 50)

if __name__ == "__main__":
    criar_adenina()
