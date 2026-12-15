#!/usr/bin/env python3
"""Deterministic checks for the additive V3.52 typed-record matrix reference.

This is bounded reference evidence. It does not implement or validate KSODI.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Optional


ORDER = ("K", "S", "O", "D", "I")
EQUAL_WEIGHTS = tuple(Decimal("0.2") for _ in ORDER)


@dataclass(frozen=True)
class TypedCell:
    status: str
    value: Optional[Decimal] = None
    reason: Optional[str] = None

    @classmethod
    def numeric(cls, value: str) -> "TypedCell":
        return cls(status="numeric", value=Decimal(value))


@dataclass(frozen=True)
class TypedRecord:
    record_id: str
    cells: tuple[TypedCell, ...]
    native_source_availability: str
    current_source_access: str
    permitted_reuse: tuple[str, ...]


def complete_z(record: TypedRecord) -> tuple[str, Optional[tuple[Decimal, ...]]]:
    statuses = tuple(cell.status for cell in record.cells)
    if all(status == "numeric" for status in statuses):
        return "numeric", tuple(cell.value for cell in record.cells if cell.value is not None)
    if "not_observable" in statuses:
        return "not_observable", None
    return "not_applicable", None


def canonical_ik(record: TypedRecord) -> tuple[str, Optional[Decimal]]:
    status, z = complete_z(record)
    if z is None:
        return status, None
    return "numeric", sum(weight * value for weight, value in zip(EQUAL_WEIGHTS, z))


def reuse_allowed(record: TypedRecord, operation: str) -> bool:
    if operation == "derived_record_comparison":
        return any(
            policy in record.permitted_reuse
            for policy in (
                "exact_replay",
                "same_profile_comparison",
                "derived_record_comparison_only",
            )
        )
    if operation == "source_remeasurement":
        return (
            "exact_replay" in record.permitted_reuse
            and record.native_source_availability in {"retained", "retained_restricted"}
            and record.current_source_access == "permitted"
        )
    return False


def main() -> None:
    n01 = TypedRecord(
        record_id="N01",
        cells=tuple(TypedCell.numeric(value) for value in ("0.8", "0.6", "0.4", "0.2", "0.1")),
        native_source_availability="retained",
        current_source_access="permitted",
        permitted_reuse=("exact_replay", "same_profile_comparison"),
    )
    n02 = TypedRecord(
        record_id="N02",
        cells=tuple(TypedCell.numeric(value) for value in ("0.1", "0.2", "0.4", "0.6", "0.8")),
        native_source_availability="deleted_after_derivation",
        current_source_access="not_possible",
        permitted_reuse=("derived_record_comparison_only",),
    )
    n03 = TypedRecord(
        record_id="N03",
        cells=(
            TypedCell.numeric("0.8"),
            TypedCell.numeric("0.9"),
            TypedCell(status="not_observable", reason="no admitted grounding basis"),
            TypedCell.numeric("0.85"),
            TypedCell.numeric("0.1"),
        ),
        native_source_availability="retained_restricted",
        current_source_access="not_permitted",
        permitted_reuse=("derived_record_comparison_only",),
    )

    status_1, ik_1 = canonical_ik(n01)
    status_2, ik_2 = canonical_ik(n02)
    status_3, ik_3 = canonical_ik(n03)

    # Test A: a row-wise dot product and the equivalent numeric-matrix row
    # calculation are the same operation over the same retained operands.
    matrix = tuple(complete_z(record)[1] for record in (n01, n02))
    matrix_ik = tuple(
        sum(weight * value for weight, value in zip(EQUAL_WEIGHTS, row))
        for row in matrix
        if row is not None
    )
    assert status_1 == status_2 == "numeric"
    assert (ik_1, ik_2) == matrix_ik

    # Test B: a typed non-result is propagated and never substituted with zero.
    assert status_3 == "not_observable"
    assert ik_3 is None

    # Test C: equal scalar projections retain distinguishable labelled rows.
    assert ik_1 == ik_2 == Decimal("0.42")
    z1 = complete_z(n01)[1]
    z2 = complete_z(n02)[1]
    assert z1 is not None and z2 is not None and z1 != z2
    assert tuple(b - a for a, b in zip(z1, z2)) == tuple(
        Decimal(value) for value in ("-0.7", "-0.4", "0.0", "0.4", "0.7")
    )

    # Test D: retained derived comparison does not imply source remeasurement.
    assert reuse_allowed(n02, "derived_record_comparison")
    assert not reuse_allowed(n02, "source_remeasurement")

    # Test E: existing but restricted source is not equivalent to current
    # permission to access and remeasure it.
    assert not reuse_allowed(n03, "source_remeasurement")

    print("PASS 5/5")
    print(f"IK_w N01 = {ik_1:.12f}")
    print(f"IK_w N02 = {ik_2:.12f}")
    print(f"N03 canonical IK status = {status_3}")
    print("N02 derived comparison = allowed")
    print("N02 source remeasurement = denied")
    print("N03 restricted-source remeasurement = denied")


if __name__ == "__main__":
    main()
