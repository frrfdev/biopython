#!/usr/bin/env python3
"""
Script para encontrar todas as localizações de uma substring t
dentro de uma string s de DNA.

Retorna as posições iniciais de todas as ocorrências da substring t.
"""

def find_substring_locations(s, t):
    """
    Encontra todas as localizações da substring t na string s.
    
    Args:
        s: String de DNA onde buscar
        t: Substring para encontrar
        
    Returns:
        Lista de posições onde t ocorre em s (1-indexed)
    """
    locations = []
    len_t = len(t)
    len_s = len(s)
    
    # Verificar se t não é mais longo que s
    if len_t > len_s:
        return locations
    
    # Iterar sobre todas as possíveis posições iniciais
    for i in range(len_s - len_t + 1):
        # Extrair substring de mesmo comprimento que t
        substring = s[i:i+len_t]
        
        # Verificar se corresponde
        if substring == t:
            locations.append(i + 1)  # +1 para 1-indexed
    
    return locations

def find_substring_locations_with_details(s, t):
    """
    Encontra localizações e mostra detalhes do processo.
    
    Args:
        s: String de DNA onde buscar
        t: Substring para encontrar
        
    Returns:
        Lista de posições onde t ocorre em s (1-indexed)
    """
    print("\nProcesso de busca:")
    print("-" * 70)
    print(f"  String s: {s}")
    print(f"  Substring t: {t}")
    print(f"  Comprimento de s: {len(s)}")
    print(f"  Comprimento de t: {len(t)}")
    print("-" * 70)
    print()
    
    locations = []
    len_t = len(t)
    len_s = len(s)
    
    # Verificar se t não é mais longo que s
    if len_t > len_s:
        print(f"  ⚠️  Substring t é mais longa que s!")
        return locations
    
    # Iterar sobre todas as possíveis posições iniciais
    for i in range(len_s - len_t + 1):
        # Extrair substring de mesmo comprimento que t
        substring = s[i:i+len_t]
        
        # Verificar se corresponde
        if substring == t:
            locations.append(i + 1)  # +1 para 1-indexed
            
            # Mostrar detalhes desta ocorrência
            print(f"  Posição {i+1:2d}: s[{i}:{i+len_t}] = '{substring}' ✓")
    
    print("-" * 70)
    return locations

def find_using_string_methods(s, t):
    """
    Usa métodos de string do Python para encontrar localizações.
    
    Args:
        s: String de DNA onde buscar
        t: Substring para encontrar
        
    Returns:
        Lista de posições onde t ocorre em s (1-indexed)
    """
    locations = []
    start = 0
    
    while True:
        # Encontrar próxima ocorrência
        pos = s.find(t, start)
        
        if pos == -1:
            break
        
        locations.append(pos + 1)  # +1 para 1-indexed
        start = pos + 1
    
    return locations

def find_substring_locations_biopython(s, t):
    """
    Encontra localizações usando Biopython.
    
    Nota: Biopython não tem uma função específica para isso,
    mas podemos usar objetos Seq para manipulação de strings de DNA.
    
    Args:
        s: String de DNA onde buscar
        t: Substring para encontrar
        
    Returns:
        Lista de posições onde t ocorre em s (1-indexed)
    """
    from Bio.Seq import Seq
    
    # Criar objetos Seq
    s_seq = Seq(s)
    t_seq = Seq(t)
    
    # Usar método find do Python em strings Biopython
    locations = []
    s_str = str(s_seq)
    t_str = str(t_seq)
    
    start = 0
    while True:
        pos = s_str.find(t_str, start)
        if pos == -1:
            break
        locations.append(pos + 1)
        start = pos + 1
    
    return locations

def main():
    """
    Função principal para executar a busca de substring.
    """
    print("=" * 70)
    print("ENCONTRAR LOCALIZAÇÕES DE SUBSTRING EM DNA")
    print("=" * 70)
    print()
    
    # Exemplo do dataset
    s = "CAAATTTCTCAAATTTACTTCAAATTTCCAAATTTGGTGACCAAATTTTGGCTGGCATTGCGTCAGACATCTTGTTACAACACAAATTTCAACAAATTTAAATCTACCATGCAAATTTGTGCTCATCCAAATTTCAAATTTCAAATTTCCAAATTTATCAAATTTCAAATTTCAAATTTATACGGACAAATTTCAAATTTCAAATTTTCAAATTTACAAATTTCAAATTTTACACTACAAATTTTCAAATTTGTTACAAATCAAATTTTAGGCCTGCAAATTTGAGTAGCGTTCAATACAAATTTTGCAAATTTCAAATTTGCAAATTTACAAATTTCACAAATTTGCAAATTTCAAATTTTCAGCAAATTTCAGAGCCAAATTTCCACAAATTTGACAAATTTGCAAATTTCAAATTTGCTTGCAGCTTCAAATTTGACAAATTTCCAAATTTTACAAATTTTCCGGCTAGCCGCAAATTTGGGCAAATCAAATTTCAAATTTACAAATTTTCAAATTTTCTAATTAACAAATTTGCAAATTTCAAATTTCAAATTTTCAAATTTCAAATTTAACCAGCGCAAATTTCAAATTTGCAAATTTTCAAATTTCAAATTTATGCAAATTTCAAATTTGCAAATTTTCGCAAATTTCAGCAAATTTCAAATTTCAAATTTCTGGCAAATTTCAAATTTAAGTATGGGGTAACAAATTTTCAAATTTGCAAATTTCAAATTTCAACAAATTTGCAGCAAATTTGCAAATTTCAAATTTAACCGTCCAAATTTAACAAATTTCAAATTTCAAATTTTCAAATTTCAAATTTACAAATTTCAAAACCAAATTTGCGGCAAATTTTCTCAAATTTTTACAAATTTCAAATTTACCAAATTTGCCGCAAATTTCGCAAATTTCAAATTTTTTGTACTTCGCAAATTTCAAATTTCAAATTTCAAATTTCAAATTTATCAAATTTCGTCAA"
    t = "CAAATTTCA"
    
    # Encontrar localizações com detalhes
    locations = find_substring_locations_with_details(s, t)
    
    print("\nResultados:")
    print("-" * 50)
    print(f"  Localizações de '{t}' em '{s}': {locations}")
    print("-" * 50)
    print()
    
    # Verificar com métodos diferentes
    print("\nVerificação com diferentes métodos:")
    print("-" * 60)
    
    # Método manual
    locations_manual = find_substring_locations(s, t)
    print(f"  Método manual:      {locations_manual}")
    
    # Método find() do Python
    locations_find = find_using_string_methods(s, t)
    print(f"  Método str.find():   {locations_find}")
    
    # Usando Biopython
    locations_biopython = find_substring_locations_biopython(s, t)
    print(f"  Método Biopython:   {locations_biopython}")
    
    print("-" * 60)
    
    # Verificar se todos os métodos dão o mesmo resultado
    if locations == locations_manual == locations_find == locations_biopython:
        print("  ✓ Todos os métodos produzem o mesmo resultado!")
    else:
        print("  ✗ Os métodos produzem resultados diferentes!")
    print()
    
    # Explicação do conceito
    print("Sobre a busca de substring:")
    print("-" * 60)
    print("  • s[j:k] representa a substring de s da posição j até k")
    print("  • A posição é baseada em 0 (s[0] é o primeiro caractere)")
    print("  • Retornamos posições 1-indexed (s[1] é o primeiro)")
    print("  • Substrings podem ocorrer múltiplas vezes")
    print()
    print("  Notação s[j:k]:")
    print("    • j: posição inicial (inclusiva)")
    print("    • k: posição final (exclusiva)")
    print("    • Exemplo: s[2:5] extrai da posição 2 até 4")
    print("-" * 60)
    print()
    
    # Exemplo adicional
    print("Exemplo adicional:")
    print("-" * 50)
    s2 = "AUGCUUCAGAAAGGUCUUACG"
    t2 = "UUU"
    locations2 = find_substring_locations(s2, t2)
    print(f"  s = {s2}")
    print(f"  t = {t2}")
    print(f"  Localizações: {locations2}")
    print("-" * 50)
    print()
    
    print("=" * 70)

if __name__ == "__main__":
    main()
