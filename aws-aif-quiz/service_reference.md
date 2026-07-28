# Serviços AWS para a prova AIF-C01 — Consulta Rápida

Ordem alfabética pelo nome do serviço, **ignorando os prefixos _Amazon_ e _AWS_** (para você achar "Textract" ou "Rekognition" direto). Cada item tem uma linha do que faz + uma dica de prova. As confusões clássicas estão no final.

---

## A

**AI Service Cards (AWS)**

- Documentação oficial de uso responsável, limitações e casos de uso de cada serviço de IA da AWS.
- **Prova:** transparência de **serviços da AWS** = AI Service Cards. Transparência do **seu** modelo = SageMaker Model Cards.

**AWS Artifact**

- Portal self-service para baixar relatórios de conformidade da AWS (SOC, ISO, PCI DSS).
- **Prova:** questão pede "evidência/relatório de compliance para auditores" → Artifact.

**Amazon Athena**

- Consulta dados no S3 diretamente com SQL, sem servidor e sem carregar nada.
- **Prova:** análise ad-hoc e serverless sobre S3 → Athena. Data warehouse com performance sustentada → Redshift.

**AWS Audit Manager**

- Automatiza a coleta de evidências e mapeia seus recursos contra frameworks de auditoria.
- **Prova:** Artifact = baixar relatórios da AWS. Audit Manager = auditar o **seu** ambiente continuamente.

**Amazon Augmented AI (A2I)**

- Insere revisão humana em previsões de ML com baixa confiança ou em amostras aleatórias.
- **Prova:** "human-in-the-loop" em **inferência/produção** → A2I. Rotular dados de **treino** → SageMaker Ground Truth.

**Amazon Aurora PostgreSQL / RDS (pgvector)**

- Banco relacional gerenciado que, com a extensão pgvector, armazena embeddings para RAG.
- **Prova:** vector stores aceitos pelo Bedrock Knowledge Bases: OpenSearch Serverless (padrão), Aurora PostgreSQL, Neptune Analytics, MongoDB Atlas, Pinecone e Redis Enterprise.

---

## B

**Amazon Bedrock**

- Acesso serverless, via uma única API, a foundation models de vários fornecedores (Anthropic, Meta, Mistral, Amazon etc.).
- **Prova:** GenAI gerenciada, sem infraestrutura → Bedrock. Seus dados **não** treinam o modelo base.

**Amazon Bedrock Agents**

- Orquestra um FM para executar tarefas de múltiplas etapas chamando APIs e funções Lambda.
- **Prova:** "executar ações", "integrar com sistemas externos", "action groups" → Agents. Apenas responder com base em documentos → Knowledge Bases.

**Amazon Bedrock Guardrails**

- Aplica filtros de conteúdo nocivo, tópicos negados, palavras bloqueadas, redação de PII e checagem de embasamento.
- **Prova:** qualquer requisito de segurança, tópico proibido ou PII em GenAI → Guardrails. O "contextual grounding check" é o recurso anti-alucinação.

**Amazon Bedrock Knowledge Bases**

- RAG totalmente gerenciado: ingestão, chunking, embeddings, indexação e recuperação.
- **Prova:** "usar dados próprios sem fine-tuning" e "reduzir alucinação" → RAG. É mais barato e rápido que fine-tuning.

**Amazon Bedrock Model Evaluation**

- Compara foundation models usando métricas automáticas ou avaliação por humanos.
- **Prova:** "escolher o modelo mais adequado" → Model Evaluation. Métricas: ROUGE (resumo), BLEU (tradução), BERTScore, perplexidade.

**Amazon Bedrock Prompt Management e Flows**

- Cria, versiona e testa prompts (Management) e monta fluxos visuais de GenAI (Flows).
- **Prova:** governança e reuso de prompts → Prompt Management. Orquestração visual sem código → Prompt Flows.

---

## C

**AWS CloudTrail**

- Registra todas as chamadas de API da conta para auditoria e rastreabilidade.
- **Prova:** "quem chamou, o quê e quando" → CloudTrail. Desempenho e logs de aplicação → CloudWatch.

**Amazon CloudWatch**

- Coleta métricas, logs e alarmes de recursos e aplicações.
- **Prova:** monitorar latência, invocações e erros de endpoints do SageMaker ou do Bedrock → CloudWatch.

**Amazon Comprehend**

- NLP em texto: sentimento, entidades, idioma, frases-chave, tópicos e detecção de PII.
- **Prova:** só trabalha com **texto**, nunca imagem. PII dentro de texto → Comprehend. PII em buckets S3 → Macie.

**Amazon Comprehend Medical**

- Extrai entidades clínicas (medicamentos, diagnósticos, dosagens) de texto médico não estruturado.
- **Prova:** saúde + texto clínico → Comprehend Medical. Áudio de consulta → AWS HealthScribe.

**AWS Config**

- Avalia e registra continuamente a conformidade da configuração dos recursos.
- **Prova:** "meus recursos estão em conformidade com a política?" → Config.

---

## D

**AWS Data Exchange**

- Marketplace para assinar e consumir datasets de terceiros.
- **Prova:** "obter dados externos para treinar o modelo" → Data Exchange.

**AWS DeepRacer**

- Carrinho autônomo em escala 1:18 usado para aprender reinforcement learning na prática.
- **Prova:** reinforcement learning como aprendizado prático → DeepRacer. É ferramenta educacional, não de produção.

---

## E

**Amazon EC2 (famílias P, G, Trn, Inf)**

- Instâncias com aceleradores para treinar e servir modelos.
- **Prova:** P e G = GPU NVIDIA. Trn (Trainium) = treino barato. Inf (Inferentia) = inferência barata.

**Amazon EMR**

- Cluster gerenciado de Spark/Hadoop para processar big data em escala.
- **Prova:** processamento distribuído de volumes muito grandes → EMR. ETL serverless e leve → Glue.

---

## F

**Amazon Fraud Detector**

- Detecta fraude online (contas falsas, pagamentos suspeitos) com ML sem exigir código.
- **Prova:** a palavra "fraude" na questão → Fraud Detector, direto.

---

## G

**AWS Glue (+ DataBrew e Data Catalog)**

- ETL serverless com catálogo de metadados; DataBrew limpa e prepara dados visualmente.
- **Prova:** "transformar dados sem gerenciar servidor" → Glue. "Sem código, visual, limpeza" → DataBrew.

---

## H

**AWS HealthScribe**

- Transcreve conversas clínico-paciente e gera notas médicas estruturadas automaticamente.
- **Prova:** áudio clínico → HealthScribe (usa Transcribe Medical + Comprehend Medical por trás).

---

## I

**AWS IAM**

- Controla identidades e permissões de acesso aos recursos da AWS.
- **Prova:** resposta padrão para "acesso seguro" é **menor privilégio** e uso de **roles** em vez de chaves fixas.

---

## K

**Amazon Kendra**

- Busca inteligente e semântica em repositórios de documentos corporativos.
- **Prova:** "encontrar documentos com linguagem natural" → Kendra. "Assistente que responde e age" → Amazon Q Business.

**Amazon Kinesis**

- Ingestão e processamento de dados em streaming, em tempo real.
- **Prova:** "streaming", "tempo real", "clickstream" → Kinesis.

**AWS KMS**

- Cria e gerencia chaves de criptografia para proteger dados em repouso.
- **Prova:** "criptografia com controle da própria chave" → KMS (CMK). Em trânsito é TLS.

---

## L

**AWS Lambda**

- Executa código sob demanda, sem servidor.
- **Prova:** é o motor dos **action groups** dos Bedrock Agents e de pipelines de pré/pós-processamento.

**Amazon Lex**

- Cria chatbots de voz e texto usando intents, utterances e slots.
- **Prova:** chatbot estruturado, IVR, fluxo com intenções → Lex. Assistente GenAI corporativo → Amazon Q Business.

---

## M

**Amazon Macie**

- Descobre e classifica dados sensíveis (PII) armazenados no Amazon S3.
- **Prova:** PII **em repouso no S3** → Macie. PII dentro de um texto que você envia → Comprehend.

---

## N

**Amazon Neptune / Neptune Analytics**

- Banco de grafos; o Neptune Analytics também suporta busca vetorial.
- **Prova:** aparece como opção de vector store e em cenários com relacionamentos complexos entre dados.

**Amazon Nova**

- Família de foundation models próprios da AWS no Bedrock (texto, imagem e vídeo).
- **Prova:** multimodais da própria AWS, com bom custo-benefício. Nova Canvas gera imagem; Nova Reel gera vídeo.

---

## O

**Amazon OpenSearch Service / Serverless**

- Mecanismo de busca e análise que funciona como banco vetorial (k-NN).
- **Prova:** é o vector store **padrão** criado pelo Bedrock Knowledge Bases. Busca vetorial/semântica → OpenSearch.

---

## P

**Amazon Personalize**

- Gera recomendações personalizadas em tempo real a partir do histórico de interações.
- **Prova:** "recomendar produtos, filmes ou conteúdo" → Personalize.

**Amazon Polly**

- Converte texto em fala com voz natural (text-to-speech).
- **Prova:** TTS → Polly. SSML e lexicons controlam pronúncia e entonação. O inverso é o Transcribe.

**AWS PrivateLink / VPC endpoints**

- Permite acessar Bedrock e SageMaker de forma privada, sem sair para a internet.
- **Prova:** "tráfego não deve passar pela internet pública" → PrivateLink / VPC endpoint.

---

## Q

**Amazon Q Business**

- Assistente de GenAI corporativo conectado às fontes de dados da empresa.
- **Prova:** respeita as permissões de cada usuário nos documentos. Q Apps = mini-aplicações criadas em linguagem natural.

**Amazon Q Developer**

- Assistente de GenAI para desenvolvimento: sugere código, gera testes e faz upgrades.
- **Prova:** sucessor do CodeWhisperer. Qualquer coisa ligada a escrever ou modernizar código → Q Developer.

**Amazon QuickSight**

- Serviço de BI com dashboards; o Amazon Q in QuickSight gera insights em linguagem natural.
- **Prova:** visualização de dados e perguntas em linguagem natural sobre dashboards → QuickSight (Q).

---

## R

**Amazon Redshift**

- Data warehouse gerenciado para analytics em grande escala; o Redshift ML treina modelos via SQL.
- **Prova:** dados estruturados, BI e SQL em escala → Redshift. "Treinar modelo usando só SQL" → Redshift ML.

**Amazon Rekognition**

- Analisa imagens e vídeos: rostos, objetos, cenas, texto em cena e moderação de conteúdo.
- **Prova:** qualquer coisa **visual** → Rekognition. Texto em documento, formulário ou tabela → Textract.

---

## S

**Amazon S3**

- Armazenamento de objetos, base para datasets, artefatos de modelo e fontes de RAG.
- **Prova:** é sempre a origem dos dados nas questões. Segurança: bloquear acesso público, SSE-KMS e versionamento.

**Amazon SageMaker AI**

- Plataforma completa para construir, treinar, ajustar e implantar seus próprios modelos.
- **Prova:** "controle total", "modelo customizado", "treinar do zero" → SageMaker. "Consumir FM pronto via API" → Bedrock.

**Amazon SageMaker Autopilot**

- AutoML: testa algoritmos e hiperparâmetros e entrega o melhor modelo automaticamente.
- **Prova:** AutoML via código/notebook → Autopilot. AutoML visual sem código → Canvas.

**Amazon SageMaker Canvas**

- Interface visual sem código para analistas de negócio criarem previsões de ML.
- **Prova:** persona "analista de negócio que não programa" → Canvas.

**Amazon SageMaker Clarify**

- Detecta viés antes e depois do treino e explica previsões com valores SHAP.
- **Prova:** "viés (bias)", "fairness", "explicabilidade", "transparência" → Clarify. Também avalia FMs do JumpStart.

**Amazon SageMaker Data Wrangler**

- Prepara dados e cria features com transformações visuais.
- **Prova:** preparação de dados **dentro do SageMaker** → Data Wrangler.

**Amazon SageMaker Feature Store**

- Repositório central para armazenar, versionar e reutilizar features entre times e modelos.
- **Prova:** "reutilizar features" e "evitar divergência entre treino e inferência" → Feature Store.

**Amazon SageMaker Ground Truth**

- Rotula datasets de treino usando humanos, o Mechanical Turk ou rotulagem automática.
- **Prova:** criar dados **rotulados para treinar** → Ground Truth. Revisar previsões em produção → A2I.

**Amazon SageMaker JumpStart**

- Hub de modelos pré-treinados e soluções prontas para implantar ou fazer fine-tuning.
- **Prova:** "começar rápido com modelo open source" ou "fine-tuning com controle" → JumpStart.

**Amazon SageMaker Model Cards**

- Documenta propósito, riscos, métricas e decisões de cada modelo em um registro único.
- **Prova:** governança do **seu** modelo → Model Cards. Visão geral de todos os modelos → Model Dashboard.

**Amazon SageMaker Model Monitor**

- Detecta drift de dados, de modelo e de viés em endpoints em produção.
- **Prova:** "qualidade caiu depois do deploy" ou "data drift" → Model Monitor.

**Amazon SageMaker Pipelines**

- Orquestra workflows de MLOps de ponta a ponta (CI/CD para machine learning).
- **Prova:** "automatizar retreinamento" e "MLOps reproduzível" → Pipelines.

**Amazon SageMaker Studio**

- IDE web unificada que reúne todas as ferramentas do ciclo de vida de ML.
- **Prova:** ambiente único de trabalho para cientistas de dados → Studio.

---

## T

**Amazon Textract**

- Extrai texto, formulários, tabelas e campos de documentos digitalizados e PDFs.
- **Prova:** documento, fatura, formulário ou tabela → Textract. Precisa de revisão humana? Textract integra com A2I.

**Amazon Titan**

- Família de foundation models da AWS no Bedrock, incluindo texto, imagem e embeddings.
- **Prova:** **Titan Text Embeddings** é a escolha padrão para vetorizar documentos em RAG.

**AWS Trainium e AWS Inferentia**

- Chips próprios da AWS: Trainium para treinamento, Inferentia para inferência.
- **Prova:** "reduzir custo de treino" → Trainium. "Reduzir custo/latência de inferência" → Inferentia.

**Amazon Transcribe**

- Converte áudio em texto (speech-to-text), com diarização, vocabulário customizado e redação de PII.
- **Prova:** legendas, transcrição de call center → Transcribe. Gerar áudio a partir de texto → Polly.

**Amazon Translate**

- Tradução automática neural entre idiomas.
- **Prova:** "traduzir conteúdo" → Translate. Detectar o idioma antes → Comprehend.

---

## W

**AWS Well-Architected Framework**

- Boas práticas em pilares (segurança, custo, performance, sustentabilidade), com lente para ML.
- **Prova:** IA responsável se apoia em: justiça, explicabilidade, privacidade, segurança, transparência, governança, robustez e veracidade.

---

# Confusões clássicas da prova

| Par | Como diferenciar |
| --- | --- |
| Rekognition x Textract | Imagem/vídeo e cenas x documentos, formulários e tabelas. |
| Comprehend x Macie | PII no texto que você envia x PII em repouso no S3. |
| Ground Truth x A2I | Rotular dados de treino x revisar inferências em produção. |
| Kendra x Q Business | Buscar e devolver documentos x assistente que responde e executa. |
| Lex x Q Business | Chatbot com intents definidos x assistente GenAI sobre seus dados. |
| Bedrock x SageMaker | Consumir FM via API x construir, treinar e hospedar o modelo. |
| Knowledge Bases x Fine-tuning | Injetar contexto em tempo real (barato) x alterar os pesos do modelo (caro). |
| Autopilot x Canvas | AutoML via código/SDK x AutoML visual sem código. |
| Clarify x Model Monitor | Viés e explicabilidade x drift depois do deploy. |
| Model Cards x AI Service Cards | Documenta o seu modelo x documenta os serviços de IA da AWS. |
| Polly x Transcribe | Texto para fala x fala para texto. |
| CloudTrail x CloudWatch | Auditoria de chamadas de API x métricas, logs e alarmes. |
| Trainium x Inferentia | Chip de treinamento x chip de inferência. |
| Temperature x Top-P x Top-K | Todos controlam aleatoriedade; valor baixo = resposta mais determinística e factual. |