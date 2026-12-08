# PonteEscolar - Tradutor Psicoeducacional (Projeto P0)

Projeto desenvolvido para o curso de LLM do Instituto Hardware BR (HBR).

## Problema Escolhido
Uma pessoa que realiza **atendimento e acompanhamento em psicologia escolar** precisa transformar **anotações técnicas e fragmentadas sobre o comportamento e aprendizagem de um aluno** em **dois guias práticos e sem jargões (um para o professor/equipe pedagógica e outro para a família)**, porque atualmente enfrenta **falta de tempo para redigir materiais adaptados e barreiras de comunicação causadas por termos clínicos complexos**.

## Público-Alvo
Psicólogos escolares e orientadores educacionais que precisam alinhar estratégias pedagógicas e de acolhimento entre a escola e a família.

## Justificativa para o uso de LLM
A tarefa exige adaptação de registro linguístico (traduzir termos técnicos da psicologia para linguagem didática para o docente e coloquial/empática para os pais simultaneamente), mantendo coerência semântica e ética — algo inviável com regras de programação tradicionais (`if/else`).

---

## Como Instalar e Configurar
1. Clone este repositório e entre na pasta do projeto:
   ```bash
   git clone https://github.com
   cd estudos-llm
   ```
2. Crie e ative o ambiente virtual Python:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # No Windows (PowerShell)
   ```
3. Instale as dependências necessárias:
   ```bash
   python -m pip install -r requirements.txt
   ```
4. Crie um arquivo `.env` na raiz do projeto (baseado no `.env.example`) e insira sua chave gratuita do Google AI Studio:
   ```text
   GEMINI_API_KEY=sua_chave_api_aqui
   ```

## Como Executar a Aplicação
Com o ambiente virtual ativado, rode o arquivo principal:
```bash
python main.py
```
Digite ou cole as observações técnicas do aluno no terminal. O sistema removerá automaticamente dados sensíveis (CPFs, datas e telefones) localmente via expressões regulares (Regex) antes de consultar o modelo `gemini-2.5-flash` (`temperature=0.3`).

## Como Executar os Testes Simulados
Para validar a anonimização de dados e o tratamento de entradas vazias ou curtas sem consumir cota da API, execute:
```bash
python -m pytest
```

## Limitações Conhecidas
* A aplicação funciona exclusivamente via linha de comando (terminal), não possuindo interface gráfica ou web.
* Não realiza leitura direta de arquivos externos (como PDFs ou imagens de laudos), exigindo que o texto seja colado manualmente.
* Depende de conexão ativa com a internet e da disponibilidade da API gratuita do Google Gemini.

## Vídeo de Demonstração
* **Assista no YouTube (Não Listado):** https://www.youtube.com/watch?v=fUT2o7wtk1U
