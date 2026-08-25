from __future__ import annotations

from typing import Any

from app.models.records import AuditEntry


class AuditBuilder:
    """
    Builds structured audit entries for record transformations.
    """

    def __init__(self) -> None:
        self.entries: list[AuditEntry] = []

    def add(
        self,
        field: str,
        operation: str,
        original_value: Any,
        normalized_value: Any,
        rule: str,
        changed: bool = False,
        success: bool = True,
        message: str | None = None,
    ) -> AuditEntry:
        entry = AuditEntry(
            field=field,
            operation=operation,
            original_value=original_value,
            normalized_value=normalized_value,
            rule=rule,
            changed=changed,
            success=success,
            message=message,
        )

        self.entries.append(entry)

        return entry

    def build(self) -> list[AuditEntry]:
        return list(self.entries)