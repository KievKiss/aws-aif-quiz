from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ExamDomain:
    number: int
    name: str
    weight: int  # percentual do conteudo pontuado no guia oficial


# Dominios oficiais do exame AWS Certified AI Practitioner (AIF-C01).
EXAM_DOMAINS: dict[int, ExamDomain] = {
    1: ExamDomain(1, "Fundamentos de IA e ML", 20),
    2: ExamDomain(2, "Fundamentos de IA generativa", 24),
    3: ExamDomain(3, "Aplicacoes de foundation models", 28),
    4: ExamDomain(4, "Diretrizes para IA responsavel", 14),
    5: ExamDomain(5, "Seguranca, conformidade e governanca para solucoes de IA", 14),
}

# Formato oficial da prova.
EXAM_QUESTION_COUNT = 65
EXAM_DURATION_SECONDS = 90 * 60
# A prova usa nota escalonada (100 a 1000, aprovacao com 700). Aqui usamos 70% de
# acertos como referencia aproximada.
EXAM_PASS_PERCENT = 70.0


def domain_label(number: int) -> str:
    domain = EXAM_DOMAINS.get(number)
    if domain is None:
        return "Sem dominio"
    return f"Dominio {domain.number}: {domain.name}"
