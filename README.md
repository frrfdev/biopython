# Biopython - Exemplo de Adenina

Este é um projeto simples para demonstrar como usar Biopython para criar e manipular adeninas.

## Requisitos

- Python 3.10 ou superior
- UV (gerenciador de pacotes Python)

## Instalação

1. Clone ou navegue até o diretório do projeto:

```bash
cd /home/feliper/Projects/biopython
```

2. Instale as dependências usando UV:

```bash
# Se você já tem UV instalado
uv sync

# Se você não tem UV instalado, instale primeiro:
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Execução

Execute o script da adenina:

```bash
uv run python adenina.py
```

## O que este script faz?

O script `adenina.py` demonstra várias funcionalidades do Biopython:

1. **Criação de adenina no DNA**: Cria uma sequência de DNA contendo apenas adenina
2. **Criação de adenina no RNA**: Cria uma sequência de RNA contendo apenas adenina
3. **Operações básicas**:
   - Complementar (A → T/U)
   - Complementar reversa
   - Transcrição (DNA → RNA)
   - Tradução (RNA → Proteína)
4. **SeqRecord**: Cria registros com metadados
5. **Informações biológicas**: Mostra propriedades da adenina

## Conceitos Básicos

### O que é Adenina?

A adenina é uma das quatro bases nitrogenadas que compõem o DNA e RNA:

- **DNA**: A (Adenina), T (Timina), C (Citocina), G (Guanina)
- **RNA**: A (Adenina), U (Uracila), C (Citocina), G (Guanina)

### Pareamento de Bases

A adenina sempre se pareia com:
- **Timina** no DNA (A-T, 2 ligações de hidrogênio)
- **Uracila** no RNA (A-U, 2 ligações de hidrogênio)

## Recursos Úteis

- [Documentação Oficial do Biopython](https://biopython.org/)
- [Tutorial do Biopython](http://biopython.org/DIST/docs/tutorial/Tutorial.html)
- [Documentação do UV](https://github.com/astral-sh/uv)

## Próximos Passos

Para continuar aprendendo Biopython, você pode:

1. Experimentar criar outras bases nitrogenadas (Timina, Citocina, Guanina)
2. Criar sequências mais longas de DNA/RNA
3. Trabalhar com arquivos FASTA
4. Fazer análises de sequências
5. Trabalhar com estruturas de proteínas
