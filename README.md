# ETL Telefones 📞

> *"44.000 registros de telefone com erros — tratados automaticamente em segundos."*

---

## O problema

Dado real, problema real.

Um arquivo TXT com **44.000 registros de telefone** chegou cheio de inconsistências — caracteres especiais, formatos misturados, números inválidos e sem nenhum padrão definido.

Tratar isso manualmente no Excel seria inviável. A solução foi um pipeline ETL em Python que automatiza todo o processo do dado bruto até o CSV pronto para uso.

---

## Como funciona

```
telefones_com_erros.txt
         ↓
    [ Extração ]       lê linha a linha
         ↓
  [ Transformação ]    limpa, classifica e formata
         ↓
      [ Carga ]        exporta CSV compatível com Excel
         ↓
telefones_tratados.csv
```

**Output do pipeline:**
```
17:59:10  INFO     Extraídos 44,000 registros
17:59:10  INFO     Válidos: 29,333/44,000 (66.7%)
17:59:10  INFO     Exportado: data/telefones_tratados.csv
──────────────────────────────────────────
  Total      : 44,000
  Válidos    : 29,333 (66.7%)
  Celulares  :  7,301
  Fixos      : 22,032
  Inválidos  : 14,667
  Arquivo    : data/telefones_tratados.csv
──────────────────────────────────────────
```
**Arquivo CSV Pronto para uso:**

<img width="772" height="840" alt="image" src="https://github.com/user-attachments/assets/edf07438-6355-4ecd-b01d-1eb6b59adb17" />

---

## Regras de classificação

| Padrão | Tipo | Formato de saída |
|---|---|---|
| 11 dígitos + começa com 9 após DDD | CELULAR | (DD) 9XXXX-XXXX |
| 10 dígitos | FIXO | (DD) XXXX-XXXX |
| 11 dígitos + não começa com 9 | FIXO/OUTROS | (DD) XXXXX-XXXX |
| Fora do padrão | INVÁLIDO | — |

---

## Como usar

**1. Clone o repositório**
```bash
git clone https://github.com/hugodevelopment/etl_telefones.git
```

**2. Coloque seu arquivo TXT na pasta data/**
```
etl_telefones/
└── data/
    └── telefones_com_erros.txt   ← aqui
```

**3. Rode o pipeline**
```bash
python main.py
```

O CSV tratado será gerado em `data/telefones_tratados.csv`.

---

## Estrutura do projeto

```
etl_telefones/
├── data/
│   └── telefones_com_erros.txt   ← entrada
├── src/
│   ├── phone_parser.py           ← limpeza e classificação
│   ├── etl.py                    ← extract, transform, load
│   └── pipeline.py               ← orquestrador
├── main.py                       ← ponto de entrada
└── README.md
```

Cada módulo tem uma responsabilidade única — nenhum sabe o que o outro faz internamente, só recebe e entrega.

---

## Decisões técnicas

**`@dataclass` para modelar os registros**
Cada número vira uma instância da classe `Telefone` com atributos tipados — mais legível e menos propenso a erro do que dicionários soltos.

**`logging` no lugar de `print`**
Timestamp, nível e formato profissional — padrão de produção que facilita o monitoramento do pipeline.

**Separador `;` no CSV**
Compatibilidade com Excel no Brasil, que usa ponto-e-vírgula como separador padrão.

---

## Autor

**Hugo Alves da Costa**
Graduando em Física — UERJ | Analista de Dados

[LinkedIn](https://www.linkedin.com/in/hugo-costa22) • [GitHub](https://github.com/hugodevelopment)
