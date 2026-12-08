# Relatório de Execução — Projeto P0 (PonteEscolar)

## 1. Evolução por Nível
* **Nível Básico (`p0-basico`):** Implementação do núcleo funcional em Python via terminal (`main.py`), leitura da chave de API via `.env`, integração direta via API REST (`requests`) com o Google Gemini e proteção de credenciais com `.gitignore`.
* **Nível Intermediário (`p0-intermediario`):** Refatoração em funções modulares (`carregar_chave_api`, `validar_entrada`, `anonimizar_relato`, `consultar_gemini`), inclusão de filtro local com expressões regulares (Regex) para remoção preventiva de CPFs, datas e telefones (LGPD/CFP) e tratamento específico de exceções (`ValueError`, `Timeout`, `ConnectionError`, `HTTPError` 401/403/429/503).
* **Nível Avançado (`p0-avancado`):** Criação de suíte de testes unitários simulados (`test_app.py` com `pytest`), documentação completa de instalação e reprodução (`README.md`) e registro das evidências de execução.

## 2. Decisões Principais
1. **Uso de API REST pura (`requests`) em vez de SDK pesado:**
   * *Alternativa considerada:* Biblioteca oficial `google-genai`.
   * *Justificativa:* Evitou conflitos de compilação nativa (`cryptography`/Rust) em ambientes Python no Windows e proporcionou controle explícito sobre cabeçalhos (`x-goog-api-key`), payloads JSON e códigos de status HTTP.
2. **Parâmetro `temperature = 0.3` e `system_instruction` ético:**
   * *Alternativa considerada:* Temperatura padrão (`1.0`).
   * *Justificativa:* Em contextos de Psicologia Escolar, a baixa temperatura reduz a criatividade especulativa do modelo, evitando diagnósticos clínicos não solicitados e mantendo fidelidade às observações fornecidas.
3. **Anonimização local pré-envio via Regex:**
   * *Alternativa considerada:* Confiar apenas na anonimização manual do usuário.
   * *Justificativa:* Garante conformidade com a LGPD e o Código de Ética Profissional do Psicólogo, sanitizando padrões identificáveis na máquina local antes do tráfego de rede.

## 3. Testes e Resultados

| Teste | Entrada ou Situação | Resultado Esperado | Resultado Obtido |
| :--- | :--- | :--- | :--- |
| **T01 (Sucesso - Real)** | Relato técnico de aluno do 3º ano com agitação motora e baixa tolerância à frustração | Geração de dois guias estruturados (Professor e Família) sem jargões ou diagnósticos | Guias gerados com estratégias didáticas e acolhedoras adequadas |
| **T02 (Sucesso - Privacidade)** | Relato contendo CPF (`123.456.789-00`) e data (`15/04/2016`) | Substituição automática por `[CPF REMOVIDO]` e `[DATA REMOVIDA]` antes do envio à API | Dados mascarados localmente e omitidos na resposta final |
| **T03 (Falha - Entrada Vazia)** | Usuário pressiona `Enter` sem digitar texto | Exibição de mensagem amigável de erro sem interrupção abrupta (`Traceback`) | Exibiu `[Erro de Entrada/Configuração]: A entrada está vazia...` |
| **T04 (Falha - Indisponibilidade)** | Oscilação momentânea do servidor da API (`HTTP 503`) | Captura da exceção `HTTPError` e orientação clara ao usuário | Erro 503 capturado e tratado com mensagem informativa |
| **T05 (Simulado - Unitário)** | Execução da suíte automatizada via `pytest` (`test_app.py`) | Aprovação nos 4 testes de validação e anonimização sem consumo de API | 4 testes aprovados (`4 passed`) |

## 4. Falhas e Limitações Encontradas
* **Bloqueio de Secret Scanning no GitHub:** Durante o Nível Básico, uma chave de API foi inserida acidentalmente no `.env.example`. O *GitHub Push Protection* bloqueou o envio (`GH013`). O histórico local foi corrigido via `git reset`, a chave exposta foi revogada e o `.env.example` foi limpo.
* **Indisponibilidade temporária do modelo (`HTTP 503` / `404`):** Durante os testes iniciais, o alias `gemini-flash-latest` apresentou sobrecarga (`503`) e nomes antigos retornaram `404`. O problema foi resolvido consultando o endpoint `/v1beta/models` e fixando o modelo ativo `gemini-2.5-flash`.
* **Limitação conhecida:** O sistema atua apenas sobre texto simples no terminal, não realizando leitura direta de documentos PDF ou imagens, o que exige que o profissional copie e cole o trecho descritivo.

## 5. Uso de IA no Desenvolvimento
* **Ferramenta utilizada:** Assistente de IA (Google Gemini).
* **Tarefa delegada:** Apoio na delimitação do escopo do problema, estruturação modular das funções em Python, configuração da chamada REST e diagnóstico de erros de ambiente/Git.
* **Resultado aproveitado:** Estrutura de funções de validação, tratamento de exceções HTTP e modelo de documentação.
* **Correções e alterações realizadas:** Ajuste do endpoint e do modelo (`gemini-2.5-flash`) após testes reais retornarem erro `404`/`503`, além de adaptação dos prompts às diretrizes éticas da Psicologia Escolar.
* **Forma de verificação:** Execução manual no terminal com casos reais/fictícios, testes de falha forçada e validação automatizada com `pytest`.

## 6. Reflexão Final
* **Principal aprendizado:** Compreender na prática o ciclo completo de engenharia de uma aplicação com LLM — desde a proteção de credenciais e privacidade de dados até o tratamento de falhas reais de rede e APIs externas.
* **Competência mais desenvolvida:** Integração programática com APIs REST (C03) e versionamento estruturado com branches, Pull Requests e tags no GitHub (C02).
* **Aspecto a aprimorar:** Adicionar exportação automática dos guias gerados para arquivos formatados (`.txt` ou `.md`) para facilitar a entrega impressa aos pais e docentes.
