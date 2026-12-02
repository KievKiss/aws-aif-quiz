from __future__ import annotations

import json
from copy import deepcopy
from datetime import datetime
from pathlib import Path
from typing import Any

from src.services.quiz import AnswerRecord, QuizSession
from src.utils.resources import app_data_dir


def empty_score() -> dict[str, Any]:
    return {
        "percent": 0.0,
        "correct": 0,
        "total": 0,
        "date": None,
        "mode": None,
    }


def default_progress() -> dict[str, Any]:
    return {
        "best_score": empty_score(),
        "mode_stats": {
            "simulado": {
                "best_score": empty_score(),
                "total_quizzes": 0,
            },
            "treino": {
                "best_score": empty_score(),
                "total_quizzes": 0,
            },
            "fixacao": {
                "best_score": empty_score(),
                "total_quizzes": 0,
            },
        },
        "total_quizzes": 0,
        "recent_attempts": [],
        "service_performance": {},
        "category_performance": {},
        "difficulty_performance": {},
        "domain_performance": {},
    }


class ProgressStore:
    def __init__(self, path: Path | None = None) -> None:
        self.path = path or app_data_dir() / "progress.json"
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.data = self._load()

    def _load(self) -> dict[str, Any]:
        if not self.path.exists():
            data = default_progress()
            self._write(data)
            return data

        try:
            with self.path.open("r", encoding="utf-8") as handle:
                raw_data = json.load(handle)
            data = self._normalize(raw_data)
            self._write(data)
            return data
        except Exception:
            timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
            corrupt_path = self.path.with_suffix(f".corrupt-{timestamp}.json")
            try:
                self.path.replace(corrupt_path)
            except OSError:
                pass
            data = default_progress()
            self._write(data)
            return data

    def _normalize(self, raw_data: Any) -> dict[str, Any]:
        normalized = default_progress()
        if not isinstance(raw_data, dict):
            return normalized

        normalized["best_score"] = self._normalize_score(raw_data.get("best_score"))
        normalized["total_quizzes"] = self._safe_int(raw_data.get("total_quizzes"))

        recent_attempts = raw_data.get("recent_attempts", [])
        if isinstance(recent_attempts, list):
            normalized["recent_attempts"] = recent_attempts[:15]

        for key in (
            "service_performance",
            "category_performance",
            "difficulty_performance",
            "domain_performance",
        ):
            value = raw_data.get(key, {})
            if isinstance(value, dict):
                normalized[key] = value

        raw_mode_stats = raw_data.get("mode_stats")
        if isinstance(raw_mode_stats, dict):
            for mode_name in ("simulado", "treino", "fixacao"):
                raw_mode_entry = raw_mode_stats.get(mode_name, {})
                if isinstance(raw_mode_entry, dict):
                    normalized["mode_stats"][mode_name]["best_score"] = self._normalize_score(
                        raw_mode_entry.get("best_score")
                    )
                    normalized["mode_stats"][mode_name]["total_quizzes"] = self._safe_int(
                        raw_mode_entry.get("total_quizzes")
                    )
        else:
            if normalized["best_score"]["total"]:
                normalized["mode_stats"]["simulado"]["best_score"] = deepcopy(
                    normalized["best_score"]
                )
            normalized["mode_stats"]["simulado"]["total_quizzes"] = normalized[
                "total_quizzes"
            ]

        return normalized

    def _normalize_score(self, raw_score: Any) -> dict[str, Any]:
        score = empty_score()
        if not isinstance(raw_score, dict):
            return score

        score["percent"] = float(raw_score.get("percent", 0.0) or 0.0)
        score["correct"] = self._safe_int(raw_score.get("correct"))
        score["total"] = self._safe_int(raw_score.get("total"))
        score["date"] = raw_score.get("date")
        score["mode"] = raw_score.get("mode")
        return score

    def _safe_int(self, value: Any) -> int:
        try:
            return max(0, int(value))
        except (TypeError, ValueError):
            return 0

    def _write(self, data: dict[str, Any]) -> None:
        with self.path.open("w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)

    def save(self) -> None:
        self._write(self.data)

    def summary(self) -> dict[str, Any]:
        return deepcopy(self.data)

    def mode_summary(self, mode_name: str) -> dict[str, Any]:
        mode_stats = self.data["mode_stats"].get(mode_name, {})
        if not isinstance(mode_stats, dict):
            return {"best_score": empty_score(), "total_quizzes": 0}
        return deepcopy(mode_stats)

    def record_attempt(self, session: QuizSession) -> None:
        now = datetime.now().isoformat(timespec="seconds")
        percent = round((session.correct_count / session.total_questions) * 100, 2)
        attempt = {
            "date": now,
            "correct": session.correct_count,
            "errors": session.error_count,
            "total": session.total_questions,
            "percent": percent,
            "mode": session.attempt_label,
            "base_mode": session.mode_name,
            "review_only": session.review_only,
            "timed_out": session.timed_out,
            "domains": [
                {"domain": number, "correct": correct, "total": total}
                for number, correct, total in session.domain_breakdown()
                if number
            ],
        }

        self.data["total_quizzes"] += 1
        self.data["recent_attempts"].insert(0, attempt)
        self.data["recent_attempts"] = self.data["recent_attempts"][:15]

        mode_stats = self.data["mode_stats"].setdefault(
            session.mode_name,
            {"best_score": empty_score(), "total_quizzes": 0},
        )
        mode_stats["total_quizzes"] += 1

        self._update_best_score(
            self.data["best_score"],
            percent=percent,
            correct=session.correct_count,
            total=session.total_questions,
            date=now,
            mode=session.attempt_label,
        )
        self._update_best_score(
            mode_stats["best_score"],
            percent=percent,
            correct=session.correct_count,
            total=session.total_questions,
            date=now,
            mode=session.attempt_label,
        )

        for record in session.answered_records:
            self._update_bucket(self.data["service_performance"], record.service, record)
            self._update_bucket(self.data["category_performance"], record.category, record)
            self._update_bucket(
                self.data["difficulty_performance"], record.difficulty, record
            )
            if record.domain:
                self._update_bucket(
                    self.data["domain_performance"], str(record.domain), record
                )

        self.save()

    def _update_best_score(
        self,
        score_bucket: dict[str, Any],
        *,
        percent: float,
        correct: int,
        total: int,
        date: str,
        mode: str,
    ) -> None:
        current_percent = float(score_bucket.get("percent", 0.0) or 0.0)
        current_correct = self._safe_int(score_bucket.get("correct"))
        if percent > current_percent or (percent == current_percent and correct > current_correct):
            score_bucket["percent"] = percent
            score_bucket["correct"] = correct
            score_bucket["total"] = total
            score_bucket["date"] = date
            score_bucket["mode"] = mode

    def _update_bucket(
        self,
        bucket: dict[str, dict[str, int]],
        key: str,
        record: AnswerRecord,
    ) -> None:
        entry = bucket.setdefault(key, {"correct": 0, "total": 0})
        entry["total"] += 1
        if record.is_correct:
            entry["correct"] += 1
