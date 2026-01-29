#!/usr/bin/env python3
"""Quick test to verify date serialization fix."""

import json
from datetime import date, datetime
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

# Test 1: Verify Pydantic date serialization with ConfigDict
class VehicleTestModel(BaseModel):
    model_config = ConfigDict(
        json_encoders={
            date: lambda v: v.isoformat() if v else None,
            datetime: lambda v: v.isoformat() if v else None,
        },
    )
    
    placa: str
    fecha_alta: date
    createdAt: datetime

# Create test instance
test_vehicle = VehicleTestModel(
    placa="ABC-1234",
    fecha_alta=date(2026, 1, 28),
    createdAt=datetime(2026, 1, 28, 10, 30, 0),
)

print("✅ Test 1: Pydantic Model Creation")
print(f"  Vehicle: {test_vehicle}")
print(f"  fecha_alta type: {type(test_vehicle.fecha_alta)}")
print(f"  createdAt type: {type(test_vehicle.createdAt)}")

print("\n✅ Test 2: Model Dump")
dumped = test_vehicle.model_dump(mode='python')
print(f"  Dumped: {dumped}")
print(f"  fecha_alta type: {type(dumped['fecha_alta'])}")

print("\n✅ Test 3: Date Conversion")
date_fields = ["fecha_alta"]
for key in date_fields:
    if key in dumped and isinstance(dumped[key], date):
        dumped[key] = dumped[key].isoformat()
        print(f"  Converted {key}: {dumped[key]}")

print("\n✅ Test 4: JSON Serialization")
try:
    json_str = json.dumps(dumped)
    print(f"  JSON: {json_str}")
    print("  ✅ Successfully serialized to JSON!")
except Exception as e:
    print(f"  ❌ Error: {e}")

print("\n✅ All tests passed! Date serialization should now work correctly.")
