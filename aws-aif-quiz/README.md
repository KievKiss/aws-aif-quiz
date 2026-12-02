# Quiz AWS AI Practitioner - AIF-C01 V2

Aplicacao desktop nativa para Windows, feita em Python + PySide6, focada em fixacao dos servicos e conceitos cobrados na certificacao AWS Certified AI Practitioner (AIF-C01).

## O que mudou na V2

- Modo `Simulado`: segue o formato oficial da AIF-C01, com 65 questoes sorteadas do banco (respeitando o peso de cada dominio quando possivel), cronometro de 90 minutos, sem feedback durante a prova e resultado com nota geral e acertos por cada um dos 5 dominios oficiais.
- Modo `Fixacao`: perguntas mais diretas para decorar servico, funcao e melhor uso.
- `Card de memoria`: tela dedicada para associacoes mnemotecnicas, agora com pesquisa e cobertura completa da lista base.
- `Lista de servicos`: consulta rapida alfabetica com a mesma busca dos cards para achar recurso, funcao e dica de prova.
- Estatisticas separadas por modo, com melhor resultado individual para `Simulado` e `Fixacao`.

## O que o app entrega

- Menu inicial com escolha entre `Simulado`, `Fixacao`, `Card de memoria` e `Lista de servicos`.
- Quiz com embaralhamento de perguntas e alternativas em cada tentativa.
- Confirmacao obrigatoria antes de avancar.
- Feedback imediato com destaque visual da resposta correta e explicacao didatica.
- Resultado final com classificacao, historico de erros e revisao somente das questoes erradas.
- Cada pergunta do simulado tem o campo `domain` (1 a 5) com o dominio oficial da AIF-C01, definido em `DOMAIN_BY_ID` no `scripts/generate_questions.py`.
- Persistencia local em `%LOCALAPPDATA%\\AWS-AIF-Quiz\\progress.json`.
- Base com:
  - `90` perguntas de simulado.
  - `84` perguntas de fixacao.
  - `64` cards de memoria.
  - `64` itens na lista alfabetica de servicos.

## Estrutura

```text
aws-aif-quiz/
|- main.py
|- questions.json
|- fixation_questions.json
|- service_memory_cards.json
|- service_list.json
|- service_reference.md
|- requirements.txt
|- build.bat
|- aws_aif_quiz.spec
|- README.md
|- assets/
|  |- icon.ico
|- scripts/
|  |- generate_questions.py
|  |- generate_fixation_content.py
|  |- smoke_test.py
|  |- package_v2.ps1
|- src/
|  |- app.py
|  |- models/
|  |- services/
|  |- ui/
|  |- utils/
|- dist/
|  |- AWS-AIF-Quiz.exe
|  |- AWS-AIF-Quiz-V2.exe
```

## Como executar em desenvolvimento

```bat
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python scripts\generate_questions.py
python scripts\generate_fixation_content.py
python main.py
```

## Como compilar

No Windows, execute:

```bat
build.bat
```

O script faz:

1. Cria `.venv`.
2. Instala dependencias.
3. Gera `questions.json`.
4. Gera `fixation_questions.json`, `service_memory_cards.json` e `service_list.json`.
   O gerador usa `service_reference.md` para garantir cobertura completa dos cards e da lista.
5. Executa um smoke test.
6. Empacota a aplicacao com PyInstaller.
7. Valida o executavel `dist\AWS-AIF-Quiz-V2.exe`.

## Persistencia local

O progresso fica fora do diretorio temporario do PyInstaller:

```text
%LOCALAPPDATA%\AWS-AIF-Quiz\progress.json
```

Se o arquivo estiver ausente ou corrompido, a aplicacao recria um novo automaticamente e preserva compatibilidade com o progresso da versao anterior.

## Observacoes

- O `questions.json` e validado na inicializacao.
- O `fixation_questions.json` e carregado separadamente para o modo `Fixacao`.
- O `service_reference.md` preserva a lista base usada para gerar os cards de memoria e a lista alfabetica.
- O quiz nao altera permanentemente a lista original de perguntas.
- Os cards de memoria sao associacoes de estudo, nao confirmacoes oficiais da origem dos nomes pela AWS.
- O executavel final e `windowed`, sem abrir terminal junto com a interface.
- O embaralhamento usa Fisher-Yates implementado no codigo.
