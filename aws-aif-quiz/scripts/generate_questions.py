from __future__ import annotations

import json
from pathlib import Path


def build_question(
    question_id: str,
    question: str,
    correct: str,
    wrong_a: str,
    wrong_b: str,
    wrong_c: str,
    explanation: str,
    service: str,
    difficulty: str,
    category: str,
) -> dict[str, object]:
    options = [
        {"text": correct, "correct": True},
        {"text": wrong_a, "correct": False},
        {"text": wrong_b, "correct": False},
        {"text": wrong_c, "correct": False},
    ]
    unique_texts = {item["text"] for item in options}
    if len(unique_texts) != 4:
        raise ValueError(f"Alternativas duplicadas na pergunta {question_id}.")
    return {
        "id": question_id,
        "question": question,
        "options": options,
        "explanation": explanation,
        "service": service,
        "difficulty": difficulty,
        "category": category,
    }


# Dominio oficial da AIF-C01 de cada pergunta do simulado.
# 1 = Fundamentos de IA e ML (20%)
# 2 = Fundamentos de IA generativa (24%)
# 3 = Aplicacoes de foundation models (28%)
# 4 = Diretrizes para IA responsavel (14%)
# 5 = Seguranca, conformidade e governanca para solucoes de IA (14%)
# As categorias do app (ex.: "Pegadinhas AIF-C01", "Cenarios AIF-C01") misturam
# assuntos, por isso o mapeamento e feito pergunta a pergunta.
DOMAIN_BY_ID: dict[str, int] = {
    # Dominio 1: conceitos de ML, ciclo de vida de ML, servicos de IA prontos e dados.
    "Q008": 1, "Q009": 1, "Q010": 1, "Q012": 1, "Q013": 1, "Q015": 1,
    "Q016": 1, "Q017": 1, "Q018": 1, "Q019": 1, "Q022": 1, "Q023": 1,
    "Q024": 1, "Q025": 1, "Q026": 1, "Q027": 1, "Q028": 1, "Q029": 1,
    "Q031": 1, "Q033": 1, "Q035": 1, "Q036": 1, "Q037": 1, "Q038": 1,
    "Q039": 1, "Q040": 1, "Q041": 1, "Q042": 1, "Q043": 1, "Q044": 1,
    "Q062": 1, "Q064": 1, "Q066": 1, "Q071": 1, "Q074": 1, "Q080": 1,
    "Q081": 1, "Q083": 1, "Q084": 1, "Q087": 1, "Q090": 1,
    # Dominio 2: o que e GenAI, foundation models, servicos e infraestrutura de GenAI.
    "Q001": 2, "Q032": 2, "Q034": 2, "Q057": 2, "Q058": 2, "Q059": 2,
    "Q060": 2, "Q061": 2, "Q067": 2, "Q068": 2, "Q069": 2, "Q076": 2,
    "Q082": 2,
    # Dominio 3: RAG, vector stores, agentes, prompts e avaliacao de foundation models.
    "Q003": 3, "Q004": 3, "Q006": 3, "Q007": 3, "Q045": 3, "Q046": 3,
    "Q047": 3, "Q056": 3, "Q070": 3, "Q078": 3, "Q079": 3, "Q088": 3,
    "Q089": 3,
    # Dominio 4: vies, explicabilidade, transparencia e revisao humana.
    "Q005": 4, "Q011": 4, "Q014": 4, "Q021": 4, "Q063": 4, "Q072": 4,
    "Q073": 4, "Q086": 4,
    # Dominio 5: seguranca, privacidade, conformidade e governanca.
    "Q002": 5, "Q020": 5, "Q030": 5, "Q048": 5, "Q049": 5, "Q050": 5,
    "Q051": 5, "Q052": 5, "Q053": 5, "Q054": 5, "Q055": 5, "Q065": 5,
    "Q075": 5, "Q077": 5, "Q085": 5,
}


def main() -> None:
    questions: list[dict[str, object]] = []
    add = questions.append

    add(
        build_question(
            "Q001",
            "Qual servico da AWS oferece acesso serverless, por uma unica API, a foundation models de varios fornecedores para casos de IA generativa?",
            "Amazon Bedrock",
            "Amazon SageMaker AI",
            "Amazon Lex",
            "Amazon Kendra",
            "Amazon Bedrock e a opcao correta porque foi feito para consumir foundation models prontos com operacao gerenciada e sem criar infraestrutura de inferencia. SageMaker AI entra quando voce quer construir, treinar ou hospedar modelos sob maior controle. Lex foca em chatbots baseados em intents, e Kendra em busca semantica corporativa.",
            "Amazon Bedrock",
            "Básico",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q002",
            "Ao usar Amazon Bedrock para consumir um foundation model, qual afirmacao esta alinhada ao comportamento padrao do servico?",
            "Os dados do cliente nao sao usados para treinar automaticamente o modelo base.",
            "Os prompts sempre viram dados publicos para todos os clientes da AWS.",
            "O servico obriga o usuario a provisionar instancias EC2 para cada invocacao.",
            "O modelo so pode responder se antes tiver sido feito fine-tuning completo.",
            "No contexto da prova, Bedrock e a resposta quando a empresa quer GenAI gerenciada sem infraestrutura e com isolamento dos dados do cliente em relacao ao treinamento do modelo base. As outras alternativas contradizem exatamente esse posicionamento: nao ha EC2 obrigatoria, nao ha publicacao dos prompts e nao e preciso fine-tuning para usar o servico.",
            "Amazon Bedrock",
            "Intermediário",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q003",
            "Qual recurso do Amazon Bedrock foi projetado para um foundation model executar etapas, chamar APIs e acionar funcoes externas via action groups?",
            "Amazon Bedrock Agents",
            "Amazon Bedrock Knowledge Bases",
            "Amazon Bedrock Model Evaluation",
            "Amazon Bedrock Guardrails",
            "Bedrock Agents e a escolha correta quando o modelo precisa agir, orquestrar passos e integrar sistemas externos. Knowledge Bases serve para RAG sobre documentos. Model Evaluation compara modelos. Guardrails controla seguranca e politicas de resposta.",
            "Amazon Bedrock Agents",
            "Intermediário",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q004",
            "Uma equipe quer responder perguntas com base em documentos internos sem alterar os pesos do foundation model. Qual recurso gerenciado da AWS atende melhor esse objetivo?",
            "Amazon Bedrock Knowledge Bases",
            "Amazon SageMaker Ground Truth",
            "Amazon Bedrock Model Evaluation",
            "Amazon Personalize",
            "Knowledge Bases e a resposta classica de RAG na prova: ingestao, chunking, embeddings, indexacao e recuperacao sobre dados proprios sem fine-tuning. Ground Truth rotula dados de treino, Model Evaluation compara modelos, e Personalize faz recomendacoes.",
            "Amazon Bedrock Knowledge Bases",
            "Intermediário",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q005",
            "Qual recurso do Amazon Bedrock deve ser priorizado quando a empresa precisa bloquear topicos proibidos, redigir PII e reduzir respostas alucinadas em uma aplicacao de GenAI?",
            "Amazon Bedrock Guardrails",
            "Amazon KMS",
            "AWS CloudTrail",
            "Amazon SageMaker Model Monitor",
            "Bedrock Guardrails foi criado exatamente para filtros de conteudo, negacao de topicos, redacao de PII e checagem de embasamento contextual. KMS cuida de criptografia, CloudTrail de auditoria de chamadas de API e Model Monitor de drift em endpoints de ML.",
            "Amazon Bedrock Guardrails",
            "Intermediário",
            "Segurança e IA responsável",
        )
    )
    add(
        build_question(
            "Q006",
            "Se o objetivo for comparar foundation models usando metricas como BLEU, ROUGE ou avaliacao humana antes de escolher um deles, qual recurso atende melhor?",
            "Amazon Bedrock Model Evaluation",
            "Amazon Bedrock Prompt Management",
            "Amazon SageMaker Clarify",
            "Amazon Q Business",
            "Model Evaluation existe para comparar modelos e apoiar a escolha do FM mais adequado. Prompt Management governa prompts, Clarify trata vies e explicabilidade, e Q Business e um assistente corporativo.",
            "Amazon Bedrock Model Evaluation",
            "Avançado",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q007",
            "Qual recurso do Bedrock foi feito para criar, versionar, testar prompts e tambem desenhar fluxos visuais de GenAI sem precisar montar tudo manualmente?",
            "Amazon Bedrock Prompt Management e Flows",
            "Amazon Bedrock Knowledge Bases",
            "Amazon Lex",
            "Amazon OpenSearch Service",
            "Prompt Management e Flows atacam governanca e reuso de prompts, alem da orquestracao visual. Knowledge Bases e para RAG, Lex e chatbot com intents, e OpenSearch e mecanismo de busca e vetor.",
            "Amazon Bedrock Prompt Management e Flows",
            "Intermediário",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q008",
            "Qual servico da AWS deve ser escolhido quando a equipe precisa construir, treinar, ajustar e implantar modelos proprios com mais controle sobre o ciclo de vida de ML?",
            "Amazon SageMaker AI",
            "Amazon Bedrock",
            "Amazon Q Business",
            "Amazon Polly",
            "SageMaker AI e a plataforma completa para ML customizado. Bedrock simplifica o consumo de foundation models prontos. Q Business e um assistente corporativo, e Polly converte texto em fala.",
            "Amazon SageMaker AI",
            "Básico",
            "Machine learning",
        )
    )
    add(
        build_question(
            "Q009",
            "Qual recurso do SageMaker automatiza teste de algoritmos e hiperparametros para entregar o melhor modelo de ML com abordagem AutoML orientada a codigo ou notebooks?",
            "Amazon SageMaker Autopilot",
            "Amazon SageMaker Canvas",
            "Amazon SageMaker Feature Store",
            "Amazon SageMaker Studio",
            "Autopilot e AutoML mais tecnico, voltado a quem usa notebooks, SDKs ou fluxos com maior controle. Canvas e a opcao visual sem codigo. Feature Store guarda features, e Studio e o ambiente unificado.",
            "Amazon SageMaker Autopilot",
            "Intermediário",
            "Machine learning",
        )
    )
    add(
        build_question(
            "Q010",
            "Uma analista de negocio sem experiencia em programacao quer criar previsoes de ML por uma interface visual. Qual servico atende melhor?",
            "Amazon SageMaker Canvas",
            "Amazon SageMaker Autopilot",
            "Amazon EMR",
            "Amazon Bedrock Agents",
            "Canvas e a resposta de prova para o perfil sem codigo. Autopilot automatiza ML, mas e mais associado a uso tecnico por notebooks e SDKs. EMR e para big data distribuido, e Bedrock Agents orquestra acoes de GenAI.",
            "Amazon SageMaker Canvas",
            "Básico",
            "Machine learning",
        )
    )
    add(
        build_question(
            "Q011",
            "Qual servico do SageMaker deve ser usado para detectar vies e tambem explicar previsoes com tecnicas como SHAP?",
            "Amazon SageMaker Clarify",
            "Amazon SageMaker Model Monitor",
            "Amazon SageMaker Ground Truth",
            "Amazon Comprehend",
            "Clarify cobre vies, fairness e explicabilidade. Model Monitor entra depois do deploy para detectar drift ou degradacao. Ground Truth rotula dados. Comprehend faz NLP em texto.",
            "Amazon SageMaker Clarify",
            "Intermediário",
            "IA responsável",
        )
    )
    add(
        build_question(
            "Q012",
            "Depois de colocar um endpoint em producao, a equipe percebe queda de qualidade por mudanca no perfil dos dados de entrada. Qual servico da AWS foi feito para esse monitoramento?",
            "Amazon SageMaker Model Monitor",
            "Amazon SageMaker Clarify",
            "Amazon Bedrock Model Evaluation",
            "Amazon Macie",
            "Model Monitor e a escolha certa para data drift, model drift e monitoramento em producao. Clarify trata vies e explicabilidade. Model Evaluation compara FMs antes da escolha. Macie descobre dados sensiveis no S3.",
            "Amazon SageMaker Model Monitor",
            "Intermediário",
            "MLOps",
        )
    )
    add(
        build_question(
            "Q013",
            "Qual servico e mais adequado para rotular dados de treinamento com revisao humana, inclusive usando trabalho humano e rotulagem automatica quando fizer sentido?",
            "Amazon SageMaker Ground Truth",
            "Amazon Augmented AI (A2I)",
            "Amazon Textract",
            "Amazon Bedrock Guardrails",
            "Ground Truth cria datasets rotulados para treino. A2I revisa inferencias em producao. Textract extrai texto de documentos. Guardrails filtra respostas de GenAI.",
            "Amazon SageMaker Ground Truth",
            "Básico",
            "Machine learning",
        )
    )
    add(
        build_question(
            "Q014",
            "Qual servico deve ser escolhido para inserir revisao humana quando uma previsao em producao tiver baixa confianca?",
            "Amazon Augmented AI (A2I)",
            "Amazon SageMaker Ground Truth",
            "Amazon SageMaker Pipelines",
            "Amazon Kendra",
            "A2I e a resposta correta para human-in-the-loop durante inferencia. Ground Truth rotula dados de treino, Pipelines orquestra MLOps e Kendra busca documentos.",
            "Amazon Augmented AI (A2I)",
            "Básico",
            "Machine learning",
        )
    )
    add(
        build_question(
            "Q015",
            "Qual servico do SageMaker oferece um hub de modelos pre-treinados e solucoes prontas para implantacao ou fine-tuning rapido?",
            "Amazon SageMaker JumpStart",
            "Amazon SageMaker Studio",
            "Amazon Bedrock Guardrails",
            "Amazon Redshift",
            "JumpStart acelera o inicio com modelos e solucoes prontas. Studio e o ambiente de trabalho, Guardrails lida com seguranca em GenAI e Redshift e data warehouse.",
            "Amazon SageMaker JumpStart",
            "Intermediário",
            "Machine learning",
        )
    )
    add(
        build_question(
            "Q016",
            "Qual recurso do SageMaker ajuda a armazenar, versionar e reutilizar features para evitar divergencia entre treino e inferencia?",
            "Amazon SageMaker Feature Store",
            "Amazon SageMaker Data Wrangler",
            "Amazon S3",
            "Amazon Kinesis",
            "Feature Store centraliza features reutilizaveis e consistentes. Data Wrangler prepara dados, S3 armazena objetos, e Kinesis lida com streaming.",
            "Amazon SageMaker Feature Store",
            "Intermediário",
            "MLOps",
        )
    )
    add(
        build_question(
            "Q017",
            "Qual recurso do SageMaker e o mais indicado para automatizar workflows de MLOps, inclusive retreinamento e etapas reproduziveis de ponta a ponta?",
            "Amazon SageMaker Pipelines",
            "Amazon SageMaker Model Cards",
            "Amazon Athena",
            "AWS Artifact",
            "Pipelines funciona como CI/CD para ML, orquestrando etapas reproduziveis. Model Cards documenta modelos, Athena consulta dados no S3 e Artifact distribui relatorios de compliance da AWS.",
            "Amazon SageMaker Pipelines",
            "Intermediário",
            "MLOps",
        )
    )
    add(
        build_question(
            "Q018",
            "Qual ambiente da AWS concentra notebooks, preparo de dados e outras ferramentas do ciclo de vida de ML em uma IDE unificada?",
            "Amazon SageMaker Studio",
            "Amazon QuickSight",
            "AWS Glue DataBrew",
            "Amazon Lex",
            "SageMaker Studio e o ambiente central de trabalho do cientista de dados. QuickSight e BI, DataBrew prepara dados visualmente e Lex constroi bots por intents.",
            "Amazon SageMaker Studio",
            "Básico",
            "Machine learning",
        )
    )
    add(
        build_question(
            "Q019",
            "Qual recurso do SageMaker foi feito para preparar dados e criar features por transformacoes visuais dentro do ecossistema SageMaker?",
            "Amazon SageMaker Data Wrangler",
            "Amazon SageMaker Model Monitor",
            "AWS CloudTrail",
            "Amazon Personalize",
            "Data Wrangler foca preparo de dados e engenharia de atributos. Model Monitor olha producao, CloudTrail registra chamadas de API e Personalize gera recomendacoes.",
            "Amazon SageMaker Data Wrangler",
            "Intermediário",
            "Dados para ML",
        )
    )
    add(
        build_question(
            "Q020",
            "Qual recurso da AWS foi criado para documentar o proposito, riscos, metricas e decisoes do seu modelo em um registro unico?",
            "Amazon SageMaker Model Cards",
            "AI Service Cards (AWS)",
            "AWS Well-Architected Framework",
            "Amazon Bedrock Model Evaluation",
            "Model Cards documenta o seu modelo e seu processo de governanca. AI Service Cards descreve servicos de IA da AWS. Well-Architected traz boas praticas gerais. Model Evaluation compara FMs.",
            "Amazon SageMaker Model Cards",
            "Intermediário",
            "Governança",
        )
    )
    add(
        build_question(
            "Q021",
            "Qual item da AWS deve ser consultado quando voce quer entender limitacoes, uso responsavel e consideracoes de transparencia de um servico de IA da propria AWS?",
            "AI Service Cards (AWS)",
            "Amazon SageMaker Model Cards",
            "AWS Artifact",
            "Amazon Bedrock Knowledge Bases",
            "AI Service Cards explicam uso responsavel e limitacoes dos servicos de IA da AWS. Model Cards documenta o seu modelo. Artifact traz relatorios de conformidade, e Knowledge Bases trata RAG.",
            "AI Service Cards (AWS)",
            "Básico",
            "IA responsável",
        )
    )
    add(
        build_question(
            "Q022",
            "Qual servico da AWS realiza NLP em texto, identificando sentimento, entidades, idioma, frases-chave e PII?",
            "Amazon Comprehend",
            "Amazon Rekognition",
            "Amazon Translate",
            "Amazon Textract",
            "Comprehend trabalha com texto e tarefas de NLP. Rekognition olha imagens e videos. Translate traduz idiomas, e Textract extrai campos de documentos.",
            "Amazon Comprehend",
            "Básico",
            "NLP",
        )
    )
    add(
        build_question(
            "Q023",
            "Para extrair medicamentos, diagnosticos e dosagens de texto clinico nao estruturado, qual servico e o mais apropriado?",
            "Amazon Comprehend Medical",
            "AWS HealthScribe",
            "Amazon Transcribe",
            "Amazon Macie",
            "Comprehend Medical foi criado para texto clinico. HealthScribe e mais indicado para audio de consultas com geracao de notas. Transcribe transforma audio em texto, e Macie protege dados no S3.",
            "Amazon Comprehend Medical",
            "Intermediário",
            "NLP",
        )
    )
    add(
        build_question(
            "Q024",
            "Um hospital quer transcrever a conversa entre medico e paciente e gerar notas estruturadas automaticamente. Qual servico atende melhor esse caso?",
            "AWS HealthScribe",
            "Amazon Comprehend Medical",
            "Amazon Translate",
            "Amazon Kendra",
            "HealthScribe e especifico para audio clinico, combinando transcricao e resumo medico estruturado. Comprehend Medical trata texto clinico ja existente, Translate traduz e Kendra busca documentos.",
            "AWS HealthScribe",
            "Intermediário",
            "Saúde e IA",
        )
    )
    add(
        build_question(
            "Q025",
            "Qual servico da AWS converte fala em texto e pode ser usado para legendas, diarizacao e transcricao de call center?",
            "Amazon Transcribe",
            "Amazon Polly",
            "Amazon Lex",
            "Amazon Personalize",
            "Transcribe faz speech-to-text. Polly e text-to-speech. Lex cria bots baseados em intents. Personalize recomenda conteudo.",
            "Amazon Transcribe",
            "Básico",
            "Áudio",
        )
    )
    add(
        build_question(
            "Q026",
            "Qual servico da AWS gera fala natural a partir de texto, com suporte a SSML e controle de pronuncia?",
            "Amazon Polly",
            "Amazon Transcribe",
            "Amazon Comprehend",
            "Amazon Fraud Detector",
            "Polly converte texto em fala. Transcribe faz o inverso. Comprehend analisa texto, e Fraud Detector trata fraude online.",
            "Amazon Polly",
            "Básico",
            "Áudio",
        )
    )
    add(
        build_question(
            "Q027",
            "Qual servico deve ser usado quando a principal necessidade e traduzir automaticamente conteudo entre idiomas?",
            "Amazon Translate",
            "Amazon Comprehend",
            "Amazon Kendra",
            "Amazon Bedrock Guardrails",
            "Translate e especifico para traducao neural. Comprehend pode detectar idioma, mas nao e a ferramenta primaria de traducao. Kendra e busca corporativa, e Guardrails filtra saidas de GenAI.",
            "Amazon Translate",
            "Básico",
            "NLP",
        )
    )
    add(
        build_question(
            "Q028",
            "Qual servico da AWS analisa imagens e videos para detectar rostos, objetos, cenas e moderacao de conteudo?",
            "Amazon Rekognition",
            "Amazon Textract",
            "Amazon Comprehend",
            "Amazon Athena",
            "Rekognition cobre analise visual de imagens e videos. Textract e especializado em documentos. Comprehend atua em texto, e Athena consulta dados no S3.",
            "Amazon Rekognition",
            "Básico",
            "Visão computacional",
        )
    )
    add(
        build_question(
            "Q029",
            "Qual servico da AWS deve ser usado para extrair texto, formularios, tabelas e campos de PDFs ou documentos digitalizados?",
            "Amazon Textract",
            "Amazon Rekognition",
            "Amazon Translate",
            "Amazon Bedrock Agents",
            "Textract e a resposta correta para documentos, formularios, tabelas e faturas. Rekognition olha cenas e objetos em imagens e videos. Translate traduz textos e Agents orquestra acoes de GenAI.",
            "Amazon Textract",
            "Básico",
            "Documentos",
        )
    )
    add(
        build_question(
            "Q030",
            "Qual servico da AWS descobre e classifica PII armazenada em buckets do Amazon S3?",
            "Amazon Macie",
            "Amazon Comprehend",
            "Amazon Lex",
            "AWS Config",
            "Macie protege dados sensiveis em repouso no S3. Comprehend detecta PII dentro do texto enviado para analise. Lex cria bots e Config acompanha conformidade de recursos.",
            "Amazon Macie",
            "Básico",
            "Segurança e governança",
        )
    )
    add(
        build_question(
            "Q031",
            "Qual servico e mais adequado quando a empresa quer busca inteligente em repositorios de documentos corporativos usando linguagem natural?",
            "Amazon Kendra",
            "Amazon Q Business",
            "Amazon Lex",
            "Amazon CloudWatch",
            "Kendra foi desenhado para busca semantica em documentos corporativos. Q Business vai alem da busca e funciona como assistente GenAI conectado aos dados. Lex e bot por intents, e CloudWatch e observabilidade.",
            "Amazon Kendra",
            "Intermediário",
            "Busca semântica",
        )
    )
    add(
        build_question(
            "Q032",
            "Qual servico da AWS e um assistente corporativo de GenAI conectado as fontes de dados da empresa e capaz de respeitar permissoes de cada usuario?",
            "Amazon Q Business",
            "Amazon Kendra",
            "Amazon Lex",
            "Amazon OpenSearch Service",
            "Q Business e a resposta quando a prova fala em assistente corporativo com respostas contextualizadas e respeito a autorizacoes dos usuarios. Kendra busca e retorna documentos. Lex e um bot de intents. OpenSearch e motor de busca e vetor.",
            "Amazon Q Business",
            "Intermediário",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q033",
            "Qual servico deve ser escolhido para criar chatbots de voz e texto baseados em intents, utterances e slots?",
            "Amazon Lex",
            "Amazon Q Business",
            "Amazon Bedrock Knowledge Bases",
            "Amazon Translate",
            "Lex foi feito para fluxos estruturados de conversa e IVR usando intents e slots. Q Business e assistente GenAI sobre dados corporativos. Knowledge Bases faz RAG, e Translate traduz textos.",
            "Amazon Lex",
            "Básico",
            "Conversação",
        )
    )
    add(
        build_question(
            "Q034",
            "Qual servico da AWS ajuda desenvolvedores a escrever codigo, gerar testes e modernizar aplicacoes?",
            "Amazon Q Developer",
            "Amazon Q Business",
            "Amazon QuickSight",
            "AWS DeepRacer",
            "Q Developer e o assistente voltado ao trabalho de desenvolvimento. Q Business atende usuarios corporativos de negocio. QuickSight faz BI, e DeepRacer e plataforma educacional de reinforcement learning.",
            "Amazon Q Developer",
            "Básico",
            "Produtividade com IA",
        )
    )
    add(
        build_question(
            "Q035",
            "Qual servico da AWS oferece dashboards de BI e pode responder perguntas em linguagem natural sobre visualizacoes?",
            "Amazon QuickSight",
            "Amazon Athena",
            "Amazon Kinesis",
            "Amazon Transcribe",
            "QuickSight e a plataforma de BI da AWS, incluindo perguntas em linguagem natural com Amazon Q. Athena consulta dados, Kinesis lida com streaming e Transcribe converte audio em texto.",
            "Amazon QuickSight",
            "Básico",
            "Analytics",
        )
    )
    add(
        build_question(
            "Q036",
            "Qual servico da AWS e apropriado para gerar recomendacoes personalizadas em tempo real com base no historico de interacoes do usuario?",
            "Amazon Personalize",
            "Amazon Kendra",
            "Amazon Bedrock Guardrails",
            "AWS Config",
            "Personalize atende cenarios de recomendacao de produtos, filmes ou conteudo. Kendra busca documentos, Guardrails filtra respostas de GenAI e Config avalia conformidade de recursos.",
            "Amazon Personalize",
            "Intermediário",
            "Recomendação",
        )
    )
    add(
        build_question(
            "Q037",
            "Quando a pergunta cita explicitamente deteccao de fraude online em pagamentos ou criacao de contas falsas, qual servico costuma ser a melhor resposta?",
            "Amazon Fraud Detector",
            "Amazon SageMaker Clarify",
            "Amazon Rekognition",
            "Amazon Bedrock Agents",
            "Fraud Detector e muito direto na prova para casos de fraude online. Clarify trata vies e explicabilidade. Rekognition e visao computacional, e Agents orquestra acoes em GenAI.",
            "Amazon Fraud Detector",
            "Básico",
            "Machine learning",
        )
    )
    add(
        build_question(
            "Q038",
            "Qual servico da AWS e indicado para ingestao e processamento de dados em streaming, em tempo real?",
            "Amazon Kinesis",
            "Amazon Redshift",
            "AWS Artifact",
            "Amazon Aurora PostgreSQL",
            "Kinesis e a resposta natural para streaming e clickstream. Redshift e warehouse analitico, Artifact distribui relatorios de compliance, e Aurora PostgreSQL e banco relacional.",
            "Amazon Kinesis",
            "Básico",
            "Dados e streaming",
        )
    )
    add(
        build_question(
            "Q039",
            "Qual servico da AWS deve ser escolhido para ETL serverless com catalogo de metadados, sem gerenciar servidores?",
            "AWS Glue",
            "Amazon EMR",
            "Amazon EC2",
            "AWS CloudTrail",
            "Glue cobre ETL serverless e Data Catalog. EMR e cluster big data mais pesado. EC2 exige gestao de instancias e CloudTrail serve para auditoria.",
            "AWS Glue",
            "Intermediário",
            "Dados e analytics",
        )
    )
    add(
        build_question(
            "Q040",
            "Qual servico permite consultar dados no Amazon S3 diretamente com SQL, sem precisar carregar tudo para um banco antes?",
            "Amazon Athena",
            "Amazon Redshift",
            "Amazon Kinesis",
            "Amazon Polly",
            "Athena e a resposta para analise ad hoc e serverless sobre dados no S3 usando SQL. Redshift e warehouse com foco em performance sustentada. Kinesis e streaming, e Polly gera audio.",
            "Amazon Athena",
            "Básico",
            "Dados e analytics",
        )
    )
    add(
        build_question(
            "Q041",
            "Qual servico da AWS e um data warehouse gerenciado para analytics em grande escala e ainda permite treinar modelos via SQL com Redshift ML?",
            "Amazon Redshift",
            "Amazon Athena",
            "AWS Glue",
            "Amazon Q Developer",
            "Redshift e o warehouse gerenciado da AWS para analytics em escala, com recurso de ML via SQL. Athena consulta dados no S3 sem warehouse. Glue faz ETL e Q Developer ajuda em codigo.",
            "Amazon Redshift",
            "Intermediário",
            "Dados e analytics",
        )
    )
    add(
        build_question(
            "Q042",
            "Qual servico da AWS deve ser usado quando a empresa quer assinar e consumir datasets de terceiros para treinamento ou enriquecimento de modelos?",
            "AWS Data Exchange",
            "Amazon S3",
            "AWS Config",
            "Amazon Bedrock Flows",
            "Data Exchange e o marketplace de datasets de terceiros. S3 armazena objetos, Config avalia conformidade e Bedrock Flows orquestra fluxos de GenAI.",
            "AWS Data Exchange",
            "Intermediário",
            "Dados para ML",
        )
    )
    add(
        build_question(
            "Q043",
            "Qual servico da AWS e mais apropriado para processamento distribuido de big data com Spark ou Hadoop em grande escala?",
            "Amazon EMR",
            "AWS Glue DataBrew",
            "Amazon Personalize",
            "Amazon Lex",
            "EMR atende processamento distribuido pesado com Spark e Hadoop. DataBrew foca limpeza visual de dados. Personalize faz recomendacoes e Lex cria bots.",
            "Amazon EMR",
            "Intermediário",
            "Dados e analytics",
        )
    )
    add(
        build_question(
            "Q044",
            "Qual servico da AWS costuma ser a base para armazenar datasets, artefatos de modelos e fontes de RAG?",
            "Amazon S3",
            "Amazon Polly",
            "AWS CloudTrail",
            "Amazon Lex",
            "S3 aparece com frequencia como origem e repositorio de dados em questoes de ML e IA. Polly gera audio, CloudTrail registra APIs e Lex cria chatbots.",
            "Amazon S3",
            "Básico",
            "Dados para ML",
        )
    )
    add(
        build_question(
            "Q045",
            "Qual servico e o vector store padrao criado pelo Amazon Bedrock Knowledge Bases em muitos cenarios?",
            "Amazon OpenSearch Service / Serverless",
            "Amazon DynamoDB",
            "Amazon CloudWatch",
            "AWS Artifact",
            "OpenSearch Serverless e a resposta classica de prova como vector store padrao do Bedrock Knowledge Bases. DynamoDB nao e a resposta esperada nesse contexto. CloudWatch e observabilidade e Artifact e compliance.",
            "Amazon OpenSearch Service / Serverless",
            "Intermediário",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q046",
            "Qual opcao da AWS pode servir como armazenamento vetorial para RAG ao usar a extensao pgvector em um banco relacional gerenciado?",
            "Amazon Aurora PostgreSQL / RDS (pgvector)",
            "Amazon Polly",
            "AWS Config",
            "Amazon Fraud Detector",
            "Aurora PostgreSQL com pgvector aparece na lista de vector stores aceitos para RAG. Polly, Config e Fraud Detector nao atendem esse papel.",
            "Amazon Aurora PostgreSQL / RDS (pgvector)",
            "Avançado",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q047",
            "Qual opcao da AWS e especialmente relevante quando o problema envolve relacionamentos complexos em grafo e tambem pode aparecer como vector store?",
            "Amazon Neptune / Neptune Analytics",
            "Amazon Macie",
            "Amazon Translate",
            "Amazon QuickSight",
            "Neptune e banco de grafos e o Neptune Analytics pode entrar em cenarios de busca vetorial. Macie protege dados no S3, Translate traduz idiomas e QuickSight faz BI.",
            "Amazon Neptune / Neptune Analytics",
            "Avançado",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q048",
            "Qual servico da AWS gerencia chaves de criptografia para proteger dados em repouso?",
            "AWS KMS",
            "AWS CloudTrail",
            "Amazon Kendra",
            "Amazon Transcribe",
            "KMS gerencia chaves e criptografia em repouso. CloudTrail audita APIs, Kendra faz busca semantica e Transcribe gera transcricoes.",
            "AWS KMS",
            "Básico",
            "Segurança e governança",
        )
    )
    add(
        build_question(
            "Q049",
            "Quando a prova pergunta sobre acesso seguro aos recursos da AWS, qual principio costuma ser a melhor pratica mais importante?",
            "Menor privilegio com uso de roles no AWS IAM",
            "Criar uma unica credencial permanente para todos os usuarios",
            "Permitir acesso total para simplificar a operacao",
            "Usar somente seguranca por rede, sem IAM",
            "IAM e a resposta central para controle de acesso. Na prova, a pratica preferida e menor privilegio e roles em vez de chaves fixas. As outras opcoes aumentam risco ou ignoram o controle de identidade.",
            "AWS IAM",
            "Básico",
            "Segurança e governança",
        )
    )
    add(
        build_question(
            "Q050",
            "Qual servico registra chamadas de API da conta da AWS para auditoria, rastreabilidade e investigacao?",
            "AWS CloudTrail",
            "Amazon CloudWatch",
            "AWS KMS",
            "Amazon SageMaker Canvas",
            "CloudTrail responde ao classico 'quem chamou o que e quando'. CloudWatch cobre logs, metricas e alarmes operacionais. KMS faz criptografia e Canvas oferece AutoML visual.",
            "AWS CloudTrail",
            "Básico",
            "Segurança e governança",
        )
    )
    add(
        build_question(
            "Q051",
            "Qual servico deve ser usado para acompanhar metricas, logs, latencia, invocacoes e alarmes de aplicacoes ou endpoints de IA na AWS?",
            "Amazon CloudWatch",
            "AWS CloudTrail",
            "AWS Artifact",
            "Amazon Translate",
            "CloudWatch e observabilidade: metricas, logs e alarmes. CloudTrail e auditoria de chamadas de API. Artifact e relatorios de compliance, e Translate traduz textos.",
            "Amazon CloudWatch",
            "Básico",
            "Operações",
        )
    )
    add(
        build_question(
            "Q052",
            "Qual servico da AWS avalia continuamente se a configuracao dos recursos esta em conformidade com regras e politicas?",
            "AWS Config",
            "AWS Artifact",
            "Amazon Bedrock Agents",
            "Amazon SageMaker JumpStart",
            "Config monitora conformidade da configuracao dos recursos. Artifact fornece documentos de compliance da AWS. Agents executa acoes com FMs, e JumpStart acelera modelos pre-treinados.",
            "AWS Config",
            "Intermediário",
            "Segurança e governança",
        )
    )
    add(
        build_question(
            "Q053",
            "Qual servico da AWS deve ser consultado para baixar relatórios como SOC, ISO ou PCI DSS emitidos pela propria AWS?",
            "AWS Artifact",
            "AWS Audit Manager",
            "AWS Config",
            "Amazon Kinesis",
            "Artifact e o portal self-service de relatorios e acordos da AWS. Audit Manager coleta evidencias do seu ambiente. Config avalia configuracoes, e Kinesis trata streaming.",
            "AWS Artifact",
            "Básico",
            "Compliance",
        )
    )
    add(
        build_question(
            "Q054",
            "Qual servico ajuda a coletar evidencias continuamente e mapear recursos do seu ambiente a frameworks de auditoria?",
            "AWS Audit Manager",
            "AWS Artifact",
            "Amazon Polly",
            "Amazon Nova",
            "Audit Manager olha para o ambiente do cliente e automatiza coleta de evidencias. Artifact entrega documentos da AWS. Polly e TTS, e Nova e familia de modelos no Bedrock.",
            "AWS Audit Manager",
            "Intermediário",
            "Compliance",
        )
    )
    add(
        build_question(
            "Q055",
            "Qual recurso da AWS permite acessar Bedrock e SageMaker de forma privada, sem trafego saindo para a internet publica?",
            "AWS PrivateLink / VPC endpoints",
            "Amazon CloudFront",
            "Amazon Kendra",
            "AWS DeepRacer",
            "PrivateLink e VPC endpoints atendem cenarios de acesso privado a servicos gerenciados. CloudFront distribui conteudo, Kendra busca documentos e DeepRacer e educacional.",
            "AWS PrivateLink / VPC endpoints",
            "Intermediário",
            "Segurança de rede",
        )
    )
    add(
        build_question(
            "Q056",
            "Qual servico costuma ser o motor dos action groups do Amazon Bedrock Agents e tambem e util em pre-processamento ou pos-processamento?",
            "AWS Lambda",
            "Amazon Athena",
            "Amazon Macie",
            "Amazon Personalize",
            "Lambda executa codigo sob demanda e aparece frequentemente por tras de action groups. Athena consulta dados, Macie protege S3 e Personalize recomenda conteudo.",
            "AWS Lambda",
            "Intermediário",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q057",
            "Se uma empresa precisa de instancias com aceleradores para treinar ou servir modelos, qual grupo de recursos da AWS costuma aparecer como resposta?",
            "Amazon EC2 com familias P, G, Trn e Inf",
            "Amazon Bedrock Guardrails",
            "AWS Artifact",
            "Amazon Translate",
            "As familias P e G trazem GPUs, Trn esta associada a Trainium para treino e Inf a Inferentia para inferencia. As outras opcoes nao sao infraestrutura computacional para modelos.",
            "Amazon EC2 (famílias P, G, Trn, Inf)",
            "Intermediário",
            "Infraestrutura de ML",
        )
    )
    add(
        build_question(
            "Q058",
            "Qual chip proprio da AWS e voltado principalmente para reduzir custo de treinamento de modelos?",
            "AWS Trainium",
            "AWS Inferentia",
            "AWS KMS",
            "Amazon Textract",
            "Trainium e desenhado para treinamento. Inferentia e focado em inferencia. KMS gerencia chaves e Textract extrai informacoes de documentos.",
            "AWS Trainium",
            "Básico",
            "Infraestrutura de ML",
        )
    )
    add(
        build_question(
            "Q059",
            "Qual chip proprio da AWS e voltado principalmente para reduzir custo e latencia de inferencia?",
            "AWS Inferentia",
            "AWS Trainium",
            "Amazon Kendra",
            "AWS Audit Manager",
            "Inferentia foi criado para inferencia eficiente. Trainium e para treinamento. Kendra e busca semantica e Audit Manager cuida de evidencias de auditoria.",
            "AWS Inferentia",
            "Básico",
            "Infraestrutura de ML",
        )
    )
    add(
        build_question(
            "Q060",
            "Qual familia de foundation models proprios da AWS no Bedrock e conhecida por capacidades multimodais com texto, imagem e video?",
            "Amazon Nova",
            "Amazon Lex",
            "AWS Glue",
            "Amazon Macie",
            "Amazon Nova e a familia multimodal da propria AWS no Bedrock. Lex e chatbot estruturado, Glue e ETL e Macie protege dados no S3.",
            "Amazon Nova",
            "Intermediário",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q061",
            "Qual familia de modelos da AWS no Bedrock e lembrada na prova especialmente pela opcao de embeddings para RAG?",
            "Amazon Titan",
            "Amazon Polly",
            "AWS Config",
            "Amazon Fraud Detector",
            "Titan inclui modelos de embeddings e aparece muito em cenarios de vetorizar documentos para RAG. Polly gera fala, Config faz conformidade e Fraud Detector atua em fraude.",
            "Amazon Titan",
            "Intermediário",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q062",
            "Qual recurso da AWS e citado como forma pratica de aprender reinforcement learning, mas nao como servico de producao para empresas?",
            "AWS DeepRacer",
            "Amazon Bedrock Knowledge Bases",
            "Amazon QuickSight",
            "AWS Artifact",
            "DeepRacer e uma plataforma educacional e competitiva para aprender reinforcement learning. As outras alternativas pertencem a dominios diferentes e nao cumprem esse papel de aprendizado pratico.",
            "AWS DeepRacer",
            "Básico",
            "Conceitos de ML",
        )
    )
    add(
        build_question(
            "Q063",
            "Qual framework da AWS reune boas praticas em pilares como seguranca, custo e performance, incluindo lentes uteis para ML e IA responsavel?",
            "AWS Well-Architected Framework",
            "AWS CloudTrail",
            "Amazon Bedrock Agents",
            "Amazon Rekognition",
            "O Well-Architected Framework orienta boas praticas arquiteturais, inclusive em ML. CloudTrail e auditoria, Bedrock Agents orquestra tarefas e Rekognition analisa imagens.",
            "AWS Well-Architected Framework",
            "Intermediário",
            "IA responsável",
        )
    )
    add(
        build_question(
            "Q064",
            "Uma questao menciona analise de imagens e videos para detectar objetos, mas outra fala em extrair tabelas e campos de faturas. Qual par de servicos diferencia corretamente esses cenarios?",
            "Amazon Rekognition para imagens e videos; Amazon Textract para documentos e formularios",
            "Amazon Textract para imagens e videos; Amazon Rekognition para tabelas e faturas",
            "Amazon Comprehend para imagens e videos; Amazon Macie para formularios",
            "Amazon Lex para imagens e videos; Amazon Transcribe para faturas",
            "Rekognition olha o mundo visual em geral, enquanto Textract e especializado em documentos, formularios e tabelas. As outras combinacoes misturam servicos de texto, seguranca ou conversa com tarefas visuais inadequadas.",
            "Amazon Rekognition / Amazon Textract",
            "Intermediário",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q065",
            "Qual afirmacao diferencia corretamente Amazon Comprehend de Amazon Macie?",
            "Comprehend detecta PII dentro do texto analisado; Macie descobre PII em repouso no Amazon S3.",
            "Comprehend e para criptografia e Macie e para dashboards.",
            "Comprehend extrai tabelas de PDFs e Macie transcreve audio.",
            "Comprehend e para streaming e Macie para recomendacoes.",
            "Essa e uma confusao classica da prova. Comprehend trabalha com NLP em texto enviado para analise. Macie procura dados sensiveis armazenados no S3. As outras opcoes atribuem funcoes de outros servicos.",
            "Amazon Comprehend / Amazon Macie",
            "Intermediário",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q066",
            "Qual comparacao esta correta entre SageMaker Ground Truth e Amazon A2I?",
            "Ground Truth rotula dados de treino; A2I revisa inferencias em producao.",
            "Ground Truth monitora drift; A2I faz ETL serverless.",
            "Ground Truth gera audio; A2I faz embeddings.",
            "Ground Truth protege S3; A2I traduz documentos.",
            "Ground Truth e para dataset de treinamento. A2I entra quando previsoes reais precisam de revisao humana por baixa confianca. As demais alternativas descrevem servicos diferentes.",
            "Amazon SageMaker Ground Truth / Amazon A2I",
            "Intermediário",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q067",
            "Qual diferenca melhor resume Amazon Kendra e Amazon Q Business?",
            "Kendra foca busca e descoberta de documentos; Q Business atua como assistente GenAI conectado aos dados e pode responder de forma mais conversacional.",
            "Kendra e para criar dashboards e Q Business para criptografia.",
            "Kendra faz transcricao de audio e Q Business faz OCR.",
            "Kendra e chip de inferencia e Q Business e chip de treinamento.",
            "Kendra e busca corporativa semantica. Q Business e um assistente de GenAI para trabalho sobre dados corporativos. As outras alternativas confundem analytics, seguranca e hardware.",
            "Amazon Kendra / Amazon Q Business",
            "Intermediário",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q068",
            "Qual comparacao esta correta entre Amazon Lex e Amazon Q Business?",
            "Lex cria bots estruturados com intents e slots; Q Business e um assistente GenAI sobre dados corporativos.",
            "Lex e OCR de documentos; Q Business e BI.",
            "Lex e warehouse; Q Business e streaming.",
            "Lex e servico de compliance; Q Business e service card.",
            "Lex resolve fluxos conversacionais estruturados, inclusive IVR. Q Business e a resposta quando o foco e assistente corporativo com GenAI. As demais opcoes descrevem outros servicos.",
            "Amazon Lex / Amazon Q Business",
            "Intermediário",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q069",
            "Qual afirmacao diferencia melhor Amazon Bedrock de Amazon SageMaker AI?",
            "Bedrock e para consumir foundation models via API; SageMaker AI e para construir, treinar e hospedar modelos com mais controle.",
            "Bedrock e para dashboards; SageMaker AI e para OCR.",
            "Bedrock e para logs; SageMaker AI para auditoria de APIs.",
            "Bedrock e para voz; SageMaker AI para traducao.",
            "Essa e uma divisao central da prova. Bedrock simplifica o consumo de FMs prontos. SageMaker AI entrega o ciclo de vida de ML customizado. As outras opcoes pertencem a dominios diferentes.",
            "Amazon Bedrock / Amazon SageMaker AI",
            "Intermediário",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q070",
            "Quando a empresa quer usar dados proprios para melhorar respostas sem alterar pesos do modelo, qual estrategia costuma ser preferida em vez de fine-tuning?",
            "RAG com Amazon Bedrock Knowledge Bases",
            "Rotulagem com Amazon SageMaker Ground Truth",
            "Moderacao com Amazon Rekognition",
            "Criptografia com AWS KMS",
            "Knowledge Bases permite injetar contexto em tempo real, normalmente com menor custo e mais agilidade que fine-tuning. Ground Truth rotula dados, Rekognition analisa imagens e KMS cuida de criptografia.",
            "Amazon Bedrock Knowledge Bases",
            "Avançado",
            "IA generativa",
        )
    )
    add(
        build_question(
            "Q071",
            "Qual alternativa diferencia corretamente SageMaker Autopilot de SageMaker Canvas?",
            "Autopilot e AutoML orientado a codigo/notebooks; Canvas e AutoML visual sem codigo.",
            "Autopilot e OCR; Canvas e speech-to-text.",
            "Autopilot e monitoramento em producao; Canvas e compliance.",
            "Autopilot e chatbot; Canvas e vector store.",
            "Autopilot e associado a times mais tecnicos, enquanto Canvas atende perfis de negocio sem programacao. As outras opcoes tratam de dominos totalmente diferentes.",
            "Amazon SageMaker Autopilot / Amazon SageMaker Canvas",
            "Intermediário",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q072",
            "Qual comparacao esta correta entre SageMaker Clarify e SageMaker Model Monitor?",
            "Clarify trata vies e explicabilidade; Model Monitor detecta drift e degradacao apos o deploy.",
            "Clarify faz ETL; Model Monitor cria chatbots.",
            "Clarify traduz idiomas; Model Monitor gera audio.",
            "Clarify baixa relatorios SOC; Model Monitor gerencia chaves.",
            "Clarify e focado em fairness e interpretabilidade. Model Monitor observa o comportamento do modelo em producao. As outras alternativas descrevem servicos sem relacao.",
            "Amazon SageMaker Clarify / Amazon SageMaker Model Monitor",
            "Intermediário",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q073",
            "Qual afirmacao diferencia corretamente Amazon SageMaker Model Cards de AI Service Cards da AWS?",
            "Model Cards documenta o seu modelo; AI Service Cards documenta servicos de IA da AWS.",
            "Model Cards e para OCR; AI Service Cards e para streaming.",
            "Model Cards e para criptografia; AI Service Cards e para data warehouse.",
            "Model Cards e para transcricao; AI Service Cards e para traducao.",
            "Essa distincao aparece muito em governanca. Model Cards trata do seu modelo e suas metricas. AI Service Cards explica os servicos de IA da AWS. As demais alternativas nao fazem sentido para esses artefatos.",
            "Amazon SageMaker Model Cards / AI Service Cards",
            "Intermediário",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q074",
            "Qual servico converte texto em fala e qual faz o inverso, fala em texto?",
            "Amazon Polly converte texto em fala; Amazon Transcribe converte fala em texto.",
            "Amazon Transcribe converte texto em fala; Amazon Polly converte fala em texto.",
            "Amazon Lex converte texto em fala; Amazon Athena converte fala em texto.",
            "Amazon Kendra converte texto em fala; Amazon Macie converte fala em texto.",
            "Polly e TTS e Transcribe e STT. Essa e uma pegadinha comum e as outras combinacoes atribuem a servicos errados capacidades que eles nao possuem.",
            "Amazon Polly / Amazon Transcribe",
            "Básico",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q075",
            "Qual afirmacao diferencia corretamente AWS CloudTrail de Amazon CloudWatch?",
            "CloudTrail registra chamadas de API para auditoria; CloudWatch acompanha metricas, logs e alarmes.",
            "CloudTrail gera dashboards e CloudWatch rotula dados.",
            "CloudTrail traduz documentos e CloudWatch cria embeddings.",
            "CloudTrail e um chip de treino e CloudWatch um chip de inferencia.",
            "CloudTrail responde auditoria e rastreabilidade. CloudWatch responde operacao e observabilidade. As outras opcoes misturam funcoes de analytics, IA e hardware.",
            "AWS CloudTrail / Amazon CloudWatch",
            "Básico",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q076",
            "Qual diferenca esta correta entre AWS Trainium e AWS Inferentia?",
            "Trainium e focado em treinamento; Inferentia e focado em inferencia.",
            "Trainium e OCR; Inferentia e traducao.",
            "Trainium e BI; Inferentia e compliance.",
            "Trainium e busca semantica; Inferentia e streaming.",
            "A prova costuma cobrar exatamente isso: Trainium para reduzir custo de treino e Inferentia para inferencia eficiente. As outras alternativas nao se relacionam a chips de ML.",
            "AWS Trainium / AWS Inferentia",
            "Básico",
            "Pegadinhas AIF-C01",
        )
    )
    add(
        build_question(
            "Q077",
            "Uma empresa precisa acessar o Amazon Bedrock a partir de uma VPC sem trafegar pela internet publica. Qual solucao atende melhor?",
            "AWS PrivateLink / VPC endpoint",
            "Amazon QuickSight",
            "Amazon Rekognition",
            "AWS Data Exchange",
            "PrivateLink e a opcao para manter o trafego privado entre a VPC e o servico gerenciado. QuickSight e BI, Rekognition e visao computacional e Data Exchange e marketplace de dados.",
            "AWS PrivateLink / VPC endpoints",
            "Intermediário",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q078",
            "Um time quer reduzir alucinacao e usar documentos internos nas respostas sem passar pelo custo de alterar pesos do modelo. Qual e a melhor abordagem?",
            "Implementar RAG com Amazon Bedrock Knowledge Bases",
            "Treinar um novo modelo do zero em Amazon EC2",
            "Usar Amazon Polly para ler os documentos em voz alta",
            "Substituir IAM por chaves fixas",
            "Knowledge Bases e a escolha certa por combinar recuperacao de contexto com geracao, sem necessidade de retreino caro. Treinar do zero aumenta custo. Polly nao resolve contextualizacao e enfraquecer IAM piora seguranca.",
            "Amazon Bedrock Knowledge Bases",
            "Avançado",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q079",
            "Durante um projeto de RAG no Bedrock, a equipe pede o vector store padrao mais esperado nas questoes da certificacao. Qual opcao voce escolhe primeiro?",
            "Amazon OpenSearch Service / Serverless",
            "Amazon Polly",
            "AWS CloudTrail",
            "Amazon Lex",
            "OpenSearch Serverless e citado repetidamente como padrao do Bedrock Knowledge Bases. Polly, CloudTrail e Lex pertencem a outros dominios e nao sao a resposta esperada.",
            "Amazon OpenSearch Service / Serverless",
            "Intermediário",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q080",
            "Uma area de negocio quer prever demanda sem programar e sem manter notebooks de ciencia de dados. Qual servico faz mais sentido?",
            "Amazon SageMaker Canvas",
            "Amazon SageMaker Autopilot",
            "Amazon EMR",
            "AWS CloudTrail",
            "Canvas atende o perfil sem codigo. Autopilot automatiza ML, mas e mais tecnico. EMR e infraestrutura de big data e CloudTrail e auditoria.",
            "Amazon SageMaker Canvas",
            "Básico",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q081",
            "Uma central de atendimento quer transformar chamadas em texto para depois aplicar analise de sentimento. Qual servico deve entrar primeiro no fluxo?",
            "Amazon Transcribe",
            "Amazon Polly",
            "Amazon KMS",
            "Amazon Macie",
            "Para analisar sentimento de audio, primeiro voce precisa converter fala em texto com Transcribe. Depois, um servico como Comprehend pode analisar esse texto. Polly e o caminho inverso, KMS e seguranca e Macie e protecao de S3.",
            "Amazon Transcribe",
            "Intermediário",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q082",
            "Uma equipe quer um assistente que responda perguntas sobre documentos internos e respeite as permissoes de cada funcionario. Qual servico encaixa melhor?",
            "Amazon Q Business",
            "Amazon Kendra",
            "Amazon Lex",
            "Amazon Bedrock Guardrails",
            "Q Business aparece na prova justamente com o diferencial de respeitar permissoes de acesso dos usuarios nas fontes conectadas. Kendra encontra documentos, mas o enunciado aponta para assistente corporativo mais completo. Lex e bot por intents e Guardrails e controle de seguranca.",
            "Amazon Q Business",
            "Intermediário",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q083",
            "Uma clinica quer automatizar notas medicas a partir do audio das consultas. Qual servico da AWS foi criado exatamente para isso?",
            "AWS HealthScribe",
            "Amazon Comprehend Medical",
            "Amazon Kendra",
            "AWS Artifact",
            "HealthScribe foi feito para audio clinico e geracao de notas estruturadas. Comprehend Medical e texto clinico, Kendra e busca e Artifact e compliance.",
            "AWS HealthScribe",
            "Intermediário",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q084",
            "Uma empresa extrai dados de formularios e precisa encaminhar automaticamente para revisao humana os casos em que a confianca estiver baixa. Qual combinacao faz mais sentido?",
            "Amazon Textract com Amazon Augmented AI (A2I)",
            "Amazon Rekognition com AWS KMS",
            "Amazon Polly com Amazon Translate",
            "Amazon QuickSight com AWS Artifact",
            "Textract resolve a extracao de formularios e A2I adiciona revisao humana em inferencias de baixa confianca. As demais combinacoes nao atacam esse fluxo de OCR com human-in-the-loop.",
            "Amazon Textract / Amazon A2I",
            "Avançado",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q085",
            "Um auditor pede evidencias continuamente atualizadas dos controles e recursos do ambiente da empresa, e nao apenas relatorios padrao da AWS. Qual servico atende melhor?",
            "AWS Audit Manager",
            "AWS Artifact",
            "Amazon Bedrock Agents",
            "Amazon Translate",
            "Artifact entrega relatorios produzidos pela AWS. Quando a necessidade e mapear o ambiente do cliente a frameworks e coletar evidencias continuamente, a resposta correta e Audit Manager.",
            "AWS Audit Manager",
            "Intermediário",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q086",
            "Antes de colocar um modelo em producao, a empresa quer avaliar risco de vies e tambem justificar previsoes para a area de compliance. Qual servico ajuda mais nesse objetivo?",
            "Amazon SageMaker Clarify",
            "Amazon SageMaker Model Monitor",
            "Amazon Kinesis",
            "Amazon Data Exchange",
            "Clarify trata fairness e explicabilidade antes e depois do treino. Model Monitor observa producao. Kinesis e streaming e Data Exchange fornece datasets.",
            "Amazon SageMaker Clarify",
            "Intermediário",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q087",
            "Depois de semanas em producao, o time suspeita que a distribuicao dos dados mudou e esta prejudicando a qualidade do modelo. Qual servico deve ser acionado?",
            "Amazon SageMaker Model Monitor",
            "Amazon SageMaker Ground Truth",
            "Amazon Polly",
            "AWS DeepRacer",
            "Model Monitor foi feito para detectar drift apos o deploy. Ground Truth rotula dados, Polly sintetiza voz e DeepRacer e educacional.",
            "Amazon SageMaker Model Monitor",
            "Intermediário",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q088",
            "Qual recurso do Bedrock e mais apropriado quando a empresa quer governar prompts reutilizaveis e montar fluxos visuais de GenAI?",
            "Amazon Bedrock Prompt Management e Flows",
            "Amazon Bedrock Knowledge Bases",
            "Amazon Comprehend Medical",
            "AWS KMS",
            "Prompt Management e Flows cobre exatamente versionamento, testes e orquestracao visual de prompts. Knowledge Bases trata RAG, Comprehend Medical analisa texto clinico e KMS faz criptografia.",
            "Amazon Bedrock Prompt Management e Flows",
            "Intermediário",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q089",
            "Se a empresa precisa comparar varios foundation models para resumo e traducao usando metricas apropriadas antes da adocao, qual recurso e a melhor resposta?",
            "Amazon Bedrock Model Evaluation",
            "Amazon Macie",
            "Amazon Lex",
            "AWS Config",
            "Model Evaluation suporta comparacao de foundation models e pode usar metricas como ROUGE e BLEU. Macie protege S3, Lex cria bots e Config monitora configuracoes.",
            "Amazon Bedrock Model Evaluation",
            "Avançado",
            "Cenários AIF-C01",
        )
    )
    add(
        build_question(
            "Q090",
            "Uma equipe quer enriquecer o treinamento de um modelo com dados de mercado comprados de terceiros. Qual servico da AWS atende diretamente essa necessidade?",
            "AWS Data Exchange",
            "Amazon CloudWatch",
            "Amazon Bedrock Guardrails",
            "Amazon Q Developer",
            "Data Exchange e o servico proprio para assinatura e consumo de datasets de terceiros. CloudWatch e observabilidade, Guardrails e seguranca de GenAI e Q Developer ajuda no desenvolvimento de software.",
            "AWS Data Exchange",
            "Intermediário",
            "Cenários AIF-C01",
        )
    )

    missing = [item["id"] for item in questions if item["id"] not in DOMAIN_BY_ID]
    if missing:
        raise ValueError(f"Perguntas sem dominio oficial: {', '.join(missing)}")
    for item in questions:
        item["domain"] = DOMAIN_BY_ID[item["id"]]

    output_path = Path(__file__).resolve().parents[1] / "questions.json"
    with output_path.open("w", encoding="utf-8") as handle:
        json.dump(questions, handle, ensure_ascii=False, indent=2)

    print(f"{len(questions)} perguntas gravadas em {output_path}")


if __name__ == "__main__":
    main()
