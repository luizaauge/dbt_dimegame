# 🥮 Jogo da Moeda

> Uma implementação em português da ferramenta terapêutica **Dime Game**, originária das técnicas da **Terapia Comportamental Dialética (DBT)**.

---

## 💡 Contexto e motivação

O **Dime Game** é uma ferramenta prática da DBT (_Dialectical Behavior Therapy_) que ajuda o paciente a avaliar, de forma estruturada, **com qual intensidade pedir algo ou dizer não** em uma determinada situação — equilibrando as próprias necessidades com o cuidado pelo relacionamento.

As plataformas que disponibilizam essa ferramenta online existem apenas em inglês, o que cria uma barreira real para falantes de português que praticam DBT. Este projeto nasceu exatamente dessa lacuna: desenvolvido por uma praticante de DBT após perceber que colegas de grupo terapêutico não conseguiam usar as ferramentas disponíveis por conta do idioma.

**Objetivo:** tornar o Dime Game acessível para falantes de português, diretamente no navegador, sem necessidade de instalação.

---

## 🖥️ Demo

> 🔗 _[Link do app após deploy no Streamlit Cloud]_

---

## ✨ Funcionalidades

- **Dois modos de jogo:**
  - *Decidindo com qual intensidade pedir algo* — guia o usuário por perguntas que avaliam se e como fazer um pedido
  - *Decidindo com qual intensidade dizer não* — ajuda a calibrar a recusa de forma assertiva
- Perguntas carregadas dinamicamente a partir de arquivos CSV
- Contagem de "moedas" acumuladas conforme as respostas
- Resultado final personalizado com base no modo e na pontuação
- Interface web responsiva — funciona no celular e no desktop

---

## 🗂️ Estrutura do projeto

```
dbt_dimegame/
├── app.py                  # App Streamlit — interface e roteamento de telas
├── main.py                 # Lógica do jogo — classes DimeGame e QuestionBank
└── questions/
    ├── quando_pedir.csv    # Perguntas do modo "pedir"
    └── dizer_nao.csv       # Perguntas do modo "dizer não"
```

### Arquitetura

O projeto separa responsabilidades em duas camadas:

**`main.py` — Lógica pura (sem UI)**

| Classe | Responsabilidade |
|---|---|
| `QuestionBank` | Carrega e gerencia as perguntas de um CSV via Pandas |
| `DimeGame` | Gerencia o estado do jogo: modo, índice atual, contagem de moedas e resultado final |

**`app.py` — Interface Streamlit**

Controla o fluxo de telas via `st.session_state`:
```
start → mode → questions → result
```
Cada tela é uma função independente, roteada no final do arquivo.

---

## 📄 Formato dos CSVs

Os arquivos em `questions/` devem ter exatamente duas colunas:

| Coluna | Descrição |
|---|---|
| `title` | Título exibido em destaque na tela da pergunta |
| `question` | Texto completo da pergunta |

Exemplo:
```csv
title,question
Prioridades,Quão importante é este objetivo para você neste momento?
Relacionamento,Pedir isso vai prejudicar sua relação com a outra pessoa?
```

---

## 🚀 Rodando localmente

### Pré-requisitos

- Python 3.10+
- pip

### Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/dbt_dimegame.git
cd dbt_dimegame

# Crie e ative um ambiente virtual
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

# Instale as dependências
pip install streamlit pandas
```

### Executando

```bash
streamlit run app.py
```

O app abrirá automaticamente em `http://localhost:8501`.

> ⚠️ **Não rode com `python app.py`** — o Streamlit precisa do seu próprio executor para funcionar corretamente.

---

## ☁️ Deploy (Streamlit Community Cloud)

1. Faça um fork ou suba o repositório para o GitHub
2. Acesse [share.streamlit.io](https://share.streamlit.io) e conecte sua conta GitHub
3. Clique em **New app** e selecione:
   - Repositório: `dbt_dimegame`
   - Branch: `main`
   - Main file: `app.py`
4. Clique em **Deploy** — em ~2 minutos o app estará online com uma URL pública

---

## 🧩 Dependências

| Pacote | Uso |
|---|---|
| `streamlit` | Framework de interface web |
| `pandas` | Leitura e manipulação dos CSVs de perguntas |

---

## 📚 Sobre o Dime Game e a DBT

A **Terapia Comportamental Dialética (DBT)** foi desenvolvida pela psicóloga Marsha Linehan e é amplamente utilizada no tratamento de desregulação emocional. O módulo de **Efetividade Interpessoal** da DBT inclui o Dime Game como ferramenta para ajudar pacientes a tomarem decisões mais equilibradas em situações de conflito ou negociação.

Recursos para saber mais (em inglês):
- [DBT Self Help — Dime Game](https://dbtselfhelp.com)
- [Linehan Institute](https://linehaninstitute.org)

---

## 🤝 Contribuindo

Contribuições são bem-vindas, especialmente:
- Revisão ou expansão das perguntas nos CSVs
- Melhorias na acessibilidade da interface
- Tradução para outros idiomas
- Testes com usuários praticantes de DBT

Abra uma _issue_ ou envie um _pull request_.

---

## 📝 Licença

Este projeto é de uso livre para fins terapêuticos e educacionais.

---

_Desenvolvido com 🥮 por uma praticante de DBT, para a comunidade lusófona._