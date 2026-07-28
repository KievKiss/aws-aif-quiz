from __future__ import annotations

import json
import re
from pathlib import Path


SERVICES = [
    {
        "id": "bedrock",
        "service": "Amazon Bedrock",
        "description": "Acesso serverless a foundation models por uma unica API, sem gerenciar infraestrutura.",
        "cue": "consumir foundation models prontos por API sem cuidar de servidores",
        "group": "genai",
        "difficulty": "Basico",
        "memory": {
            "title": "Bedrock = base rochosa",
            "story": "Pense em Bedrock como a rocha-base sobre a qual voce constroi experiencias de IA generativa.",
            "bullet_points": [
                "serve como fundacao para trabalhar com varios modelos",
                "entrega uma base pronta sem voce montar infraestrutura",
                "combina bem com a ideia de foundation models",
            ],
        },
    },
    {
        "id": "bedrock_agents",
        "service": "Amazon Bedrock Agents",
        "description": "Orquestracao de tarefas em varias etapas com chamadas a APIs e funcoes externas.",
        "cue": "fazer o modelo agir, chamar APIs e executar etapas em sequencia",
        "group": "genai",
        "difficulty": "Intermediario",
    },
    {
        "id": "bedrock_guardrails",
        "service": "Amazon Bedrock Guardrails",
        "description": "Filtros de seguranca para bloquear topicos proibidos, tratar PII e reduzir respostas inadequadas.",
        "cue": "aplicar limites de seguranca e politicas em uma aplicacao de IA generativa",
        "group": "genai",
        "difficulty": "Intermediario",
        "memory": {
            "title": "Guardrails = trilhos de protecao",
            "story": "Imagine um trem: os guardrails sao as protecoes que impedem a aplicacao de sair da rota segura.",
            "bullet_points": [
                "bloqueiam assuntos proibidos",
                "ajudam com PII e moderacao",
                "mantem a resposta dentro de limites definidos",
            ],
        },
    },
    {
        "id": "bedrock_kb",
        "service": "Amazon Bedrock Knowledge Bases",
        "description": "RAG gerenciado com ingestao, chunking, embeddings, indexacao e recuperacao de documentos.",
        "cue": "usar dados proprios em IA generativa sem fazer fine-tuning do modelo",
        "group": "genai",
        "difficulty": "Intermediario",
    },
    {
        "id": "titan",
        "service": "Amazon Titan",
        "description": "Familia de modelos da AWS no Bedrock, incluindo texto, imagem e embeddings.",
        "cue": "usar modelos da propria AWS e embeddings para vetorizar documentos",
        "group": "genai",
        "difficulty": "Basico",
        "memory": {
            "title": "Titan = grande e fundacional",
            "story": "A palavra Titan sugere algo grande e forte, o que ajuda a lembrar uma familia ampla de modelos base.",
            "bullet_points": [
                "remete a modelos robustos",
                "inclui texto, imagem e embeddings",
                "e facil associar Titan Text Embeddings a base de RAG",
            ],
        },
    },
    {
        "id": "sagemaker_ai",
        "service": "Amazon SageMaker AI",
        "description": "Plataforma completa para construir, treinar, ajustar e implantar modelos proprios.",
        "cue": "ter mais controle para criar, treinar e hospedar um modelo customizado",
        "group": "ml_platform",
        "difficulty": "Basico",
    },
    {
        "id": "canvas",
        "service": "Amazon SageMaker Canvas",
        "description": "AutoML visual sem codigo para analistas de negocio criarem previsoes.",
        "cue": "permitir que uma pessoa sem programacao crie previsoes de ML",
        "group": "ml_platform",
        "difficulty": "Basico",
        "memory": {
            "title": "Canvas = tela para montar visualmente",
            "story": "Pense em um quadro em branco onde o usuario de negocio monta previsoes sem programar.",
            "bullet_points": [
                "o trabalho acontece de forma visual",
                "nao exige notebooks ou codigo",
                "combina com a ideia de desenhar uma solucao em uma tela",
            ],
        },
    },
    {
        "id": "autopilot",
        "service": "Amazon SageMaker Autopilot",
        "description": "AutoML que testa algoritmos e hiperparametros automaticamente para encontrar o melhor modelo.",
        "cue": "automatizar a escolha de algoritmos e hiperparametros em um fluxo tecnico de ML",
        "group": "ml_platform",
        "difficulty": "Intermediario",
    },
    {
        "id": "clarify",
        "service": "Amazon SageMaker Clarify",
        "description": "Deteccao de vies e explicabilidade de previsoes com recursos de fairness e interpretabilidade.",
        "cue": "medir vies e explicar previsoes antes ou depois do treinamento",
        "group": "ml_platform",
        "difficulty": "Intermediario",
        "memory": {
            "title": "Clarify = esclarecer",
            "story": "O proprio nome sugere deixar o modelo mais claro, menos opaco e mais explicavel.",
            "bullet_points": [
                "ajuda a entender previsoes",
                "traz transparencia para o comportamento do modelo",
                "tambem conversa com o tema de fairness e vies",
            ],
        },
    },
    {
        "id": "ground_truth",
        "service": "Amazon SageMaker Ground Truth",
        "description": "Rotulagem de dados de treinamento com humanos, automacao e gerenciamento de datasets anotados.",
        "cue": "criar dados rotulados para treinar um modelo supervisionado",
        "group": "ml_platform",
        "difficulty": "Basico",
        "memory": {
            "title": "Ground Truth = verdade conhecida",
            "story": "Em ML, ground truth e a resposta correta conhecida. Isso combina com dados rotulados para treino.",
            "bullet_points": [
                "os labels representam a resposta certa esperada",
                "serve para montar datasets de treino",
                "ajuda a separar treino de revisao humana em producao",
            ],
        },
    },
    {
        "id": "model_monitor",
        "service": "Amazon SageMaker Model Monitor",
        "description": "Monitoramento de drift e degradacao de qualidade em modelos ja implantados em producao.",
        "cue": "detectar data drift depois que o modelo ja esta no ar",
        "group": "ml_platform",
        "difficulty": "Intermediario",
    },
    {
        "id": "jumpstart",
        "service": "Amazon SageMaker JumpStart",
        "description": "Catalogo de modelos pre-treinados e solucoes prontas para comecar rapido.",
        "cue": "partir de modelos prontos em vez de comecar tudo do zero",
        "group": "ml_platform",
        "difficulty": "Basico",
        "memory": {
            "title": "JumpStart = comeco rapido",
            "story": "O nome lembra aquele impulso inicial que faz um projeto sair do lugar mais rapido.",
            "bullet_points": [
                "serve para acelerar o inicio",
                "aproveita modelos prontos e templates",
                "combina com a ideia de pular etapas iniciais",
            ],
        },
    },
    {
        "id": "comprehend",
        "service": "Amazon Comprehend",
        "description": "NLP em texto para detectar sentimento, entidades, idioma, topicos e PII.",
        "cue": "analisar texto para entender sentimento, entidades ou idioma",
        "group": "text_audio",
        "difficulty": "Basico",
        "memory": {
            "title": "Comprehend = compreender",
            "story": "O nome ajuda porque o servico literalmente tenta compreender o texto que voce envia.",
            "bullet_points": [
                "entende sentimento e entidades",
                "trabalha com texto, nao com imagem",
                "e facil associar o verbo compreender a NLP",
            ],
        },
    },
    {
        "id": "comprehend_medical",
        "service": "Amazon Comprehend Medical",
        "description": "Extracao de entidades clinicas, medicamentos, diagnosticos e dosagens em texto medico.",
        "cue": "entender texto clinico e identificar termos medicos estruturados",
        "group": "text_audio",
        "difficulty": "Intermediario",
    },
    {
        "id": "healthscribe",
        "service": "AWS HealthScribe",
        "description": "Transcricao de conversas clinicas com geracao de notas medicas estruturadas.",
        "cue": "transformar audio de consulta em notas medicas organizadas",
        "group": "text_audio",
        "difficulty": "Intermediario",
        "memory": {
            "title": "HealthScribe = escriba da saude",
            "story": "Pense em um escriba que escuta a consulta e escreve o resumo medico para voce.",
            "bullet_points": [
                "health aponta para o contexto clinico",
                "scribe lembra alguem que escreve",
                "isso combina com audio virando nota estruturada",
            ],
        },
    },
    {
        "id": "transcribe",
        "service": "Amazon Transcribe",
        "description": "Conversao de audio em texto com recursos como diarizacao e vocabulario customizado.",
        "cue": "transcrever chamadas, reunioes ou audio de atendimento para texto",
        "group": "text_audio",
        "difficulty": "Basico",
    },
    {
        "id": "polly",
        "service": "Amazon Polly",
        "description": "Conversao de texto em fala com vozes naturais e suporte a SSML.",
        "cue": "gerar audio a partir de texto",
        "group": "text_audio",
        "difficulty": "Basico",
        "memory": {
            "title": "Polly = lembrete de fala repetida",
            "story": "Use Polly como um gancho mental para voz e repeticao, ajudando a lembrar que o texto ganha fala.",
            "bullet_points": [
                "o foco e produzir voz",
                "faz o caminho inverso do Transcribe",
                "e um bom atalho mental para text-to-speech",
            ],
        },
    },
    {
        "id": "translate",
        "service": "Amazon Translate",
        "description": "Traducao automatica neural entre idiomas.",
        "cue": "traduzir conteudo entre idiomas de forma automatica",
        "group": "text_audio",
        "difficulty": "Basico",
    },
    {
        "id": "rekognition",
        "service": "Amazon Rekognition",
        "description": "Analise de imagens e videos para reconhecer rostos, objetos, cenas e moderacao de conteudo.",
        "cue": "identificar elementos visuais em imagens ou videos",
        "group": "vision_docs",
        "difficulty": "Basico",
        "memory": {
            "title": "Rekognition = recognition estilizado",
            "story": "O nome parece uma versao estilizada de recognition, o que ajuda a lembrar de reconhecimento visual.",
            "bullet_points": [
                "o foco esta em reconhecer o que aparece na imagem",
                "serve para objetos, rostos e cenas",
                "ajuda a separar Rekognition de servicos de texto e documentos",
            ],
        },
    },
    {
        "id": "textract",
        "service": "Amazon Textract",
        "description": "Extracao de texto, formularios, tabelas e campos de documentos e PDFs.",
        "cue": "extrair campos e tabelas de documentos digitalizados",
        "group": "vision_docs",
        "difficulty": "Basico",
        "memory": {
            "title": "Textract = text + extract",
            "story": "O nome quase entrega a funcao: extrair texto e estrutura de documentos.",
            "bullet_points": [
                "text lembra texto",
                "extract lembra extracao",
                "ajuda a lembrar formularios, tabelas e documentos",
            ],
        },
    },
    {
        "id": "kendra",
        "service": "Amazon Kendra",
        "description": "Busca inteligente e semantica em repositorios de documentos corporativos.",
        "cue": "encontrar documentos da empresa por busca em linguagem natural",
        "group": "assistants",
        "difficulty": "Intermediario",
        "memory": {
            "title": "Kendra = centro de busca",
            "story": "Use Kendra como uma associacao de memoria para um centro inteligente de pesquisa sobre documentos.",
            "bullet_points": [
                "centraliza varias fontes de conhecimento",
                "cria um indice pesquisavel",
                "permite encontrar informacoes com linguagem natural",
            ],
        },
    },
    {
        "id": "q_business",
        "service": "Amazon Q Business",
        "description": "Assistente corporativo de IA generativa conectado aos dados e permissoes da empresa.",
        "cue": "responder perguntas sobre dados internos respeitando permissoes dos usuarios",
        "group": "assistants",
        "difficulty": "Intermediario",
    },
    {
        "id": "lex",
        "service": "Amazon Lex",
        "description": "Criacao de chatbots e IVR com intents, utterances e slots.",
        "cue": "montar um bot de conversa estruturado com intents e fluxos previsiveis",
        "group": "assistants",
        "difficulty": "Basico",
        "memory": {
            "title": "Lex = lembrete de linguagem",
            "story": "Pense em lexicon, regras e palavras. Isso ajuda a ligar Lex a conversas estruturadas e intents.",
            "bullet_points": [
                "o bot entende intents e slots",
                "serve bem para conversa guiada",
                "fica diferente de um assistente generativo mais aberto",
            ],
        },
    },
    {
        "id": "kinesis",
        "service": "Amazon Kinesis",
        "description": "Ingestao e processamento de dados em streaming, em tempo real.",
        "cue": "trabalhar com eventos chegando continuamente em tempo real",
        "group": "data",
        "difficulty": "Basico",
        "memory": {
            "title": "Kinesis = movimento continuo",
            "story": "Use o nome como gatilho para movimento, fluxo e dados correndo sem parar.",
            "bullet_points": [
                "streaming combina com movimento constante",
                "clickstream e telemetria chegam em fluxo",
                "ajuda a decorar que Kinesis e tempo real",
            ],
        },
    },
    {
        "id": "athena",
        "service": "Amazon Athena",
        "description": "Consulta SQL serverless diretamente sobre dados no Amazon S3.",
        "cue": "fazer analise ad hoc em dados no S3 sem montar um banco antes",
        "group": "data",
        "difficulty": "Basico",
    },
    {
        "id": "glue",
        "service": "AWS Glue",
        "description": "ETL serverless com catalogo de metadados para preparar e transformar dados.",
        "cue": "limpar e transformar dados sem gerenciar servidores de ETL",
        "group": "data",
        "difficulty": "Basico",
    },
    {
        "id": "redshift",
        "service": "Amazon Redshift",
        "description": "Data warehouse gerenciado para analytics em grande escala e SQL analitico.",
        "cue": "fazer analytics estruturado em larga escala em um data warehouse",
        "group": "data",
        "difficulty": "Intermediario",
    },
    {
        "id": "s3",
        "service": "Amazon S3",
        "description": "Armazenamento de objetos usado como base de datasets, artefatos e documentos.",
        "cue": "guardar arquivos, datasets e artefatos de IA em escala",
        "group": "data",
        "difficulty": "Basico",
    },
    {
        "id": "opensearch",
        "service": "Amazon OpenSearch Service / Serverless",
        "description": "Busca e analise com suporte a indice vetorial e busca semantica.",
        "cue": "usar um vector store e busca semantica em cenarios de RAG",
        "group": "data",
        "difficulty": "Intermediario",
    },
    {
        "id": "lambda",
        "service": "AWS Lambda",
        "description": "Execucao de codigo sob demanda, sem servidor, em resposta a eventos.",
        "cue": "rodar codigo rapidamente sem provisionar servidores",
        "group": "infra",
        "difficulty": "Basico",
    },
    {
        "id": "trainium",
        "service": "AWS Trainium",
        "description": "Chip da AWS para reduzir custo e aumentar eficiencia no treinamento de modelos.",
        "cue": "baratear treinamento de modelos em larga escala",
        "group": "infra",
        "difficulty": "Intermediario",
        "memory": {
            "title": "Trainium = training",
            "story": "O proprio nome puxa training, o que ajuda a lembrar que ele esta ligado a treino, nao a inferencia.",
            "bullet_points": [
                "o foco e treinamento",
                "ajuda a decorar a diferenca para Inferentia",
                "e um atalho direto para custo de treino",
            ],
        },
    },
    {
        "id": "inferentia",
        "service": "AWS Inferentia",
        "description": "Chip da AWS para reduzir custo e latencia de inferencia.",
        "cue": "servir modelos com inferencia mais barata e eficiente",
        "group": "infra",
        "difficulty": "Intermediario",
        "memory": {
            "title": "Inferentia = inference",
            "story": "A raiz do nome lembra inferencia, deixando claro que o chip foi pensado para servir modelos.",
            "bullet_points": [
                "o foco e inferencia, nao treino",
                "ajuda a lembrar custo e latencia menores na execucao",
                "faz um bom par mental com Trainium",
            ],
        },
    },
    {
        "id": "macie",
        "service": "Amazon Macie",
        "description": "Descoberta e classificacao de dados sensiveis armazenados no Amazon S3.",
        "cue": "encontrar PII e dados sensiveis em buckets do S3",
        "group": "security",
        "difficulty": "Basico",
    },
    {
        "id": "iam",
        "service": "AWS IAM",
        "description": "Controle de identidades, roles e permissoes de acesso aos recursos da AWS.",
        "cue": "aplicar menor privilegio e gerenciar quem pode acessar o que",
        "group": "security",
        "difficulty": "Basico",
    },
    {
        "id": "kms",
        "service": "AWS KMS",
        "description": "Gerenciamento de chaves para criptografar dados em repouso.",
        "cue": "proteger dados com chaves controladas pelo cliente ou pela AWS",
        "group": "security",
        "difficulty": "Basico",
    },
    {
        "id": "cloudtrail",
        "service": "AWS CloudTrail",
        "description": "Auditoria de chamadas de API para saber quem fez o que e quando.",
        "cue": "investigar quais APIs foram chamadas e por quem",
        "group": "security",
        "difficulty": "Basico",
        "memory": {
            "title": "CloudTrail = trilha na nuvem",
            "story": "Imagine um rastro deixado por cada acao na conta. Essa trilha mental combina bem com auditoria.",
            "bullet_points": [
                "deixa um rastro de chamadas de API",
                "ajuda em investigacao e compliance",
                "fica facil separar de CloudWatch, que observa operacao",
            ],
        },
    },
    {
        "id": "cloudwatch",
        "service": "Amazon CloudWatch",
        "description": "Metricas, logs e alarmes para monitorar recursos e aplicacoes.",
        "cue": "acompanhar latencia, erros e metricas operacionais",
        "group": "security",
        "difficulty": "Basico",
        "memory": {
            "title": "CloudWatch = vigia da nuvem",
            "story": "Pense em algo observando continuamente o ambiente e disparando alertas quando algo sai do normal.",
            "bullet_points": [
                "watch lembra observacao constante",
                "fica ligado a metricas e alarmes",
                "ajuda a nao confundir com CloudTrail",
            ],
        },
    },
    {
        "id": "privatelink",
        "service": "AWS PrivateLink / VPC endpoints",
        "description": "Acesso privado a servicos AWS sem trafego pela internet publica.",
        "cue": "consumir um servico gerenciado por um caminho privado dentro da rede",
        "group": "security",
        "difficulty": "Intermediario",
        "memory": {
            "title": "PrivateLink = conexao privada",
            "story": "O nome funciona como um lembrete direto de que o link entre sua VPC e o servico fica privado.",
            "bullet_points": [
                "evita internet publica",
                "combina com requisitos de rede restrita",
                "fica facil ligar o nome ao efeito de isolamento",
            ],
        },
    },
    {
        "id": "artifact",
        "service": "AWS Artifact",
        "description": "Portal para baixar relatorios e documentos de conformidade da AWS.",
        "cue": "obter evidencias oficiais como SOC, ISO e PCI DSS da propria AWS",
        "group": "security",
        "difficulty": "Basico",
    },
    {
        "id": "audit_manager",
        "service": "AWS Audit Manager",
        "description": "Coleta automatica de evidencias do seu ambiente para auditorias e frameworks de compliance.",
        "cue": "organizar evidencias do ambiente do cliente para auditoria continua",
        "group": "security",
        "difficulty": "Intermediario",
    },
    {
        "id": "fraud_detector",
        "service": "Amazon Fraud Detector",
        "description": "Deteccao de fraude online em contas, pagamentos e comportamentos suspeitos.",
        "cue": "identificar fraude digital sem montar um pipeline inteiro do zero",
        "group": "business",
        "difficulty": "Basico",
    },
    {
        "id": "personalize",
        "service": "Amazon Personalize",
        "description": "Recomendacoes personalizadas em tempo real com base no historico do usuario.",
        "cue": "sugerir produtos, filmes ou conteudos adaptados ao perfil do usuario",
        "group": "business",
        "difficulty": "Basico",
        "memory": {
            "title": "Personalize = personalizar",
            "story": "O nome praticamente resume a funcao: tornar a experiencia diferente para cada usuario.",
            "bullet_points": [
                "serve para recomendacoes individualizadas",
                "fica facil associar ao historico do usuario",
                "o nome ajuda a lembrar recomendacao em tempo real",
            ],
        },
    },
]

CATEGORY_BY_GROUP = {
    "genai": "IA generativa",
    "ml_platform": "Machine learning",
    "text_audio": "Texto e audio",
    "vision_docs": "Visao e documentos",
    "assistants": "Busca e assistentes",
    "data": "Dados e analytics",
    "infra": "Infraestrutura de ML",
    "security": "Seguranca e governanca",
    "business": "Aplicacoes de negocio",
}

REFERENCE_CATEGORY = "Consulta rapida"

CARD_NOTE = (
    "Associacao de memoria para estudo. A explicacao ajuda a decorar o nome, "
    "mas nao deve ser tratada como confirmacao oficial da origem escolhida pela AWS."
)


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
        raise ValueError(f"Alternativas duplicadas detectadas na pergunta {question_id}.")
    return {
        "id": question_id,
        "question": question,
        "options": options,
        "explanation": explanation,
        "service": service,
        "difficulty": difficulty,
        "category": category,
    }


def pick_distractors(entry: dict[str, object], lookup: dict[str, dict[str, object]]) -> list[dict[str, object]]:
    same_group = [
        service
        for service in SERVICES
        if service["group"] == entry["group"] and service["id"] != entry["id"]
    ]
    others = [service for service in SERVICES if service["id"] != entry["id"]]
    ordered = same_group + [service for service in others if service not in same_group]
    return ordered[:3]


def explanation_for_service_question(
    entry: dict[str, object],
    distractors: list[dict[str, object]],
) -> str:
    parts = [
        f"{entry['service']} e o correto porque sua funcao principal e: {entry['description']}"
    ]
    for distractor in distractors:
        parts.append(
            f"{distractor['service']} nao e a melhor resposta aqui; ele e usado para: "
            f"{distractor['description']}"
        )
    return " ".join(parts)


def explanation_for_scenario_question(
    entry: dict[str, object],
    distractors: list[dict[str, object]],
) -> str:
    parts = [
        f"{entry['service']} e o servico mais aderente porque voce precisa {entry['cue']}."
    ]
    for distractor in distractors:
        parts.append(
            f"{distractor['service']} fica melhor quando a necessidade e: "
            f"{distractor['description']}"
        )
    return " ".join(parts)


def build_fixation_questions() -> list[dict[str, object]]:
    questions: list[dict[str, object]] = []
    counter = 1

    for entry in SERVICES:
        distractors = pick_distractors(entry, {})
        category = CATEGORY_BY_GROUP[entry["group"]]

        questions.append(
            build_question(
                question_id=f"FX{counter:03d}",
                question=f"O que faz o {entry['service']}?",
                correct=entry["description"],
                wrong_a=distractors[0]["description"],
                wrong_b=distractors[1]["description"],
                wrong_c=distractors[2]["description"],
                explanation=explanation_for_service_question(entry, distractors),
                service=entry["service"],
                difficulty=entry["difficulty"],
                category=category,
            )
        )
        counter += 1

        questions.append(
            build_question(
                question_id=f"FX{counter:03d}",
                question=f"Voce precisa {entry['cue']}. Qual servico utilizar?",
                correct=entry["service"],
                wrong_a=distractors[0]["service"],
                wrong_b=distractors[1]["service"],
                wrong_c=distractors[2]["service"],
                explanation=explanation_for_scenario_question(entry, distractors),
                service=entry["service"],
                difficulty=entry["difficulty"],
                category=category,
            )
        )
        counter += 1

    return questions


def build_memory_cards() -> list[dict[str, object]]:
    cards: list[dict[str, object]] = []
    seen_services: set[str] = set()

    for entry in SERVICES:
        cards.append(memory_card_for_entry(entry))
        seen_services.add(str(entry["service"]))

    for service, description in parse_reference_services().items():
        if service in seen_services:
            continue
        cards.append(default_memory_card(service, description))

    return cards


def build_service_list_entries() -> list[dict[str, object]]:
    entries: list[dict[str, object]] = []
    seen_services: set[str] = set()

    for entry in SERVICES:
        service = str(entry["service"])
        entries.append(
            {
                "service": service,
                "description": str(entry["description"]),
                "cue": str(entry["cue"]),
                "category": CATEGORY_BY_GROUP.get(
                    str(entry["group"]),
                    REFERENCE_CATEGORY,
                ),
                "difficulty": str(entry["difficulty"]),
            }
        )
        seen_services.add(service)

    for service, description in parse_reference_services().items():
        if service in seen_services:
            continue
        entries.append(
            {
                "service": service,
                "description": description,
                "cue": description,
                "category": REFERENCE_CATEGORY,
                "difficulty": "Referencia",
            }
        )

    entries.sort(key=lambda item: service_sort_key(str(item["service"])))
    return entries


def memory_card_for_entry(entry: dict[str, object]) -> dict[str, object]:
    memory = entry.get("memory")
    if isinstance(memory, dict):
        return {
            "service": entry["service"],
            "title": memory["title"],
            "story": memory["story"],
            "bullet_points": memory["bullet_points"],
            "note": CARD_NOTE,
        }

    return default_memory_card(str(entry["service"]), str(entry["description"]))


def parse_reference_services() -> dict[str, str]:
    reference_path = Path(__file__).resolve().parents[1] / "service_reference.md"
    if not reference_path.exists():
        return {}

    services: dict[str, str] = {}
    current_service: str | None = None

    for raw_line in reference_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        match = re.match(r"^\*\*(.+?)\*\*$", line)
        if match:
            current_service = match.group(1)
            continue
        if current_service and line.startswith("- ") and "**Prova:**" not in line:
            services[current_service] = line[2:].strip()
            current_service = None

    return services


def default_memory_card(service: str, description: str) -> dict[str, object]:
    short_name = shorten_service_name(service)
    story = (
        f"Use '{short_name}' como uma associacao de memoria para lembrar esta ideia central: "
        f"{description}"
    )
    bullet_points = [
        f"pense primeiro na funcao principal: {description}",
        f"associe o nome '{short_name}' ao problema que ele resolve",
        "trate esta leitura do nome como mnemotecnica de estudo, nao como confirmacao oficial da AWS",
    ]
    return {
        "service": service,
        "title": f"{short_name} = gancho mental para lembrar a funcao",
        "story": story,
        "bullet_points": bullet_points,
        "note": CARD_NOTE,
    }


def shorten_service_name(service: str) -> str:
    short_name = service.replace("Amazon ", "").replace("AWS ", "")
    short_name = short_name.replace(" / ", " ou ")
    short_name = short_name.replace("(", "").replace(")", "")
    short_name = short_name.replace("  ", " ").strip()
    return short_name


def service_sort_key(service: str) -> str:
    return shorten_service_name(service).casefold()


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    questions_path = root / "fixation_questions.json"
    cards_path = root / "service_memory_cards.json"
    service_list_path = root / "service_list.json"

    fixation_questions = build_fixation_questions()
    memory_cards = build_memory_cards()
    service_entries = build_service_list_entries()

    with questions_path.open("w", encoding="utf-8") as handle:
        json.dump(fixation_questions, handle, ensure_ascii=False, indent=2)

    with cards_path.open("w", encoding="utf-8") as handle:
        json.dump(memory_cards, handle, ensure_ascii=False, indent=2)

    with service_list_path.open("w", encoding="utf-8") as handle:
        json.dump(service_entries, handle, ensure_ascii=False, indent=2)

    print(
        f"{len(fixation_questions)} perguntas de fixacao gravadas em {questions_path}"
    )
    print(f"{len(memory_cards)} cards de memoria gravados em {cards_path}")
    print(f"{len(service_entries)} servicos gravados em {service_list_path}")


if __name__ == "__main__":
    main()
