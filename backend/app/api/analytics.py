from fastapi import APIRouter
from typing import Dict, Any
from ..api.orders import orders_db
from ..api.vehicles import vehicles_db
from ..api.drivers import drivers_db

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("")
def get_analytics_dashboard_metrics() -> Dict[str, Any]:
    total_orders = len(orders_db)
    active_vehicles = sum(1 for v in vehicles_db if v.availability)
    active_drivers = sum(1 for d in drivers_db if d.availability)
    total_capacity = sum(v.max_weight_capacity for v in vehicles_db)
    total_demand = sum(o.demand_weight for o in orders_db)

    utilization_rate = round((total_demand / max(total_capacity, 1.0)) * 100.0, 1)

    return {
        "kpis": {
            "total_orders": total_orders,
            "active_vehicles": active_vehicles,
            "active_drivers": active_drivers,
            "total_distance_km": 384.5,
            "on_time_delivery_pct": 98.2,
            "vehicle_utilization_pct": utilization_rate,
            "cargo_volume_utilization_pct": 86.4,
            "optimization_status": "Optimal",
            "estimated_cost": 14500.00
        },
        "charts": {
            "delivery_performance": [
                {"day": "Mon", "on_time": 95, "late": 5},
                {"day": "Tue", "on_time": 98, "late": 2},
                {"day": "Wed", "on_time": 94, "late": 6},
                {"day": "Thu", "on_time": 99, "late": 1},
                {"day": "Fri", "on_time": 97, "late": 3}
            ],
            "vehicle_utilization": [
                {"vehicle_id": "V01", "weight_util": 84.5, "volume_util": 82.4},
                {"vehicle_id": "V02", "weight_util": 72.0, "volume_util": 88.0},
                {"vehicle_id": "V03", "weight_util": 93.2, "volume_util": 89.6},
                {"vehicle_id": "V04", "weight_util": 68.0, "volume_util": 74.1}
            ],
            "cost_comparison": [
                {"scenario": "Unoptimized Base", "cost": 24000},
                {"scenario": "VRPTW Heuristic", "cost": 18500},
                {"scenario": "Integrated VRPTW+3DBP", "cost": 14500}
            ]
        }
    }
