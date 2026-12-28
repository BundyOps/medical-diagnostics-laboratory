from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, Optional
import uuid

class SampleStatus(Enum):
    COLLECTED = "collected"
    ACCEPTED = "accepted"
    REJECTED = "rejected"

class BiologicalSampleType(Enum):
    BLOOD = "blood"
    URINE = "urine"

class MetricEvaluation(Enum):
    NORMAL = "normal"
    LOW = "low"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class ReferenceRange:
    minimum: float
    maximum: float
    critical_minimum: Optional[float] = None
    critical_maximum: Optional[float] = None

@dataclass
class BiologicalSample:
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    patient_id: str = ""
    sample_type: BiologicalSampleType = BiologicalSampleType.BLOOD
    volume_ml: float = 5.0
    is_hemolyzed: bool = False
    status: SampleStatus = SampleStatus.COLLECTED

@dataclass
class TestResultMetric:
    metric_name: str
    measured_value: float
    unit: str
    evaluation: MetricEvaluation = MetricEvaluation.NORMAL

@dataclass
class LabTestReport:
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    sample_id: str = ""
    doctor_license: str = ""
    metrics: Dict[str, TestResultMetric] = field(default_factory=dict)
    flagged_urgent: bool = False
