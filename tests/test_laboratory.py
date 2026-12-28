import pytest
from exceptions import SampleQualityError
from models import SampleStatus, MetricEvaluation
from services import SampleQualityAssessor, DiagnosticEngine

def test_sample_quality_acceptance(fresh_blood_sample):
    status = SampleQualityAssessor.evaluate_acceptance(fresh_blood_sample)
    assert status == SampleStatus.ACCEPTED

def test_hemolyzed_sample_rejection(fresh_blood_sample):
    fresh_blood_sample.is_hemolyzed = True
    status = SampleQualityAssessor.evaluate_acceptance(fresh_blood_sample)
    assert status == SampleStatus.REJECTED

@pytest.mark.parametrize("metric,value,unit,expected", [
    ("FASTING_GLUCOSE", 85.0, "mg/dL", MetricEvaluation.NORMAL),
    ("FASTING_GLUCOSE", 115.0, "mg/dL", MetricEvaluation.HIGH),
    ("FASTING_GLUCOSE", 40.0, "mg/dL", MetricEvaluation.CRITICAL),
    ("HEMOGLOBIN", 6.0, "g/dL", MetricEvaluation.CRITICAL),
])
def test_diagnostic_metric_evaluations(metric, value, unit, expected):
    res = DiagnosticEngine.evaluate_metric(metric, value, unit)
    assert res.evaluation == expected

def test_unaccepted_sample_cannot_compile_report(fresh_blood_sample):
    readings = {"FASTING_GLUCOSE": (90.0, "mg/dL")}
    with pytest.raises(SampleQualityError):
        DiagnosticEngine.compile_report(fresh_blood_sample, readings, "DOC-102")
