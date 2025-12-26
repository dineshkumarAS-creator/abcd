from __future__ import annotations

from dataclasses import dataclass
from typing import List

from eco_routing.core.cost_function import Preference, SegmentCostContext
from eco_routing.core.pathfinder import PathResult, Pathfinder
from eco_routing.core.road_graph import road_graph


@dataclass
class RouteExplorerRequest:
    source_lat: float
    source_lon: float
    dest_lat: float
    dest_lon: float
    vehicle_id: str
    driver_id: str
    preference: Preference


class RouteExplorerAgent:
    """Responsible ONLY for graph traversal and candidate path generation."""

    def explore(self, req: RouteExplorerRequest, max_paths: int = 3) -> List[PathResult]:
        G = road_graph.build_graph(
            req.source_lat,
            req.source_lon,
            dest_lat=req.dest_lat,
            dest_lon=req.dest_lon,
        )
        source_node = road_graph.nearest_node(req.source_lat, req.source_lon)
        dest_node = road_graph.nearest_node(req.dest_lat, req.dest_lon)

        ctx = SegmentCostContext(
            vehicle_id=req.vehicle_id,
            driver_id=req.driver_id,
            preference=req.preference,
        )

        pf = Pathfinder(G)
        return pf.shortest_path(source_node, dest_node, ctx=ctx, max_paths=max_paths)


