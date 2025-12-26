from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

from eco_routing.core.eco_score import RouteMetrics
from eco_routing.core.fuel_emission_agent import SegmentMetrics
from eco_routing.data.loaders import data_repository


@dataclass
class RouteExplanation:
    reasons: List[str]
    rejected_alternatives: List[str]
    segment_breakdown: List[Dict]


class ExplainabilityAgent:
    """Explains why a route was selected and why others were rejected."""

    def _segment_breakdown(self, route: RouteMetrics) -> List[Dict]:
        breakdown: List[Dict] = []
        for seg in route.segments:
            breakdown.append(
                {
                    "u": seg.u,
                    "v": seg.v,
                    "distance_km": seg.distance_km,
                    "time_min": seg.time_min,
                    "fuel_liters": seg.fuel_liters,
                    "co2_kg": seg.co2_kg,
                }
            )
        return breakdown

    def explain(
        self,
        chosen: RouteMetrics,
        alternatives: List[RouteMetrics],
    ) -> RouteExplanation:
        reasons: List[str] = []
        insights = data_repository.insights

        reasons.append(
            f"Selected as {chosen.label} route with EcoScore {chosen.eco_score:.1f}, "
            f"{chosen.total_fuel_l:.2f} L fuel and {chosen.total_co2_kg:.2f} kg CO₂ over "
            f"{chosen.path.total_distance_km:.2f} km."
        )

        top_seg = max(chosen.segments, key=lambda s: s.co2_kg, default=None)
        if top_seg:
            reasons.append(
                "Major CO₂ contribution from segment "
                f"{top_seg.u}->{top_seg.v} ({top_seg.co2_kg:.2f} kg); "
                "alternative segments were worse overall on fuel/CO₂ balance."
            )

        if not insights.empty and "summary" in insights.columns:
            summary = str(insights["summary"].iloc[0])
            reasons.append(f"Aligned with fleet-wide eco insights: {summary}")

        rejected: List[str] = []
        for alt in alternatives:
            cmp = []
            if alt.total_fuel_l > chosen.total_fuel_l:
                cmp.append(f"{alt.total_fuel_l - chosen.total_fuel_l:.2f} L more fuel")
            if alt.total_co2_kg > chosen.total_co2_kg:
                cmp.append(f"{alt.total_co2_kg - chosen.total_co2_kg:.2f} kg more CO₂")
            if alt.path.total_time_min > chosen.path.total_time_min:
                cmp.append(f"{alt.path.total_time_min - chosen.path.total_time_min:.1f} min slower")
            reason = ", ".join(cmp) if cmp else "dominated in eco score and time"
            rejected.append(
                f"Route (label={alt.label}, EcoScore={alt.eco_score:.1f}) rejected: {reason}."
            )

        return RouteExplanation(
            reasons=reasons[:3],
            rejected_alternatives=rejected,
            segment_breakdown=self._segment_breakdown(chosen),
        )


explainability_agent = ExplainabilityAgent()


