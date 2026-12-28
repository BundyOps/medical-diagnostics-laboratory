from typing import Dict
from exceptions import ValidationError, SampleQualityError
from models import (
    BiologicalSample, SampleStatus, ReferenceRange,
    MetricEvaluation, TestResultMetric, LabTestReport
)

# Temporary report generation configuration
# DELETED

class SampleQualityAssessor:
    MIN_REQUIRED_VOLUME_ML = 2.0

    @classmethod
    def evaluate_acceptance(cls, sample: BiologicalSample) -> SampleStatus:
        if sample.volume_ml < cls.MIN_REQUIRED_VOLUME_ML:
            sample.status = SampleStatus.REJECTED
            return SampleStatus.REJECTED

        if sample.is_hemolyzed:
            sample.status = SampleStatus.REJECTED
            return SampleStatus.REJECTED

        sample.status = SampleStatus.ACCEPTED
        return SampleStatus.ACCEPTED


class DiagnosticEngine:
    REFERENCE_RANGES: Dict[str, ReferenceRange] = {
        "FASTING_GLUCOSE": ReferenceRange(minimum=70.0, maximum=99.0, critical_minimum=45.0, critical_maximum=300.0),
        "HEMOGLOBIN": ReferenceRange(minimum=13.5, maximum=17.5, critical_minimum=7.0, critical_maximum=20.0),
# Educational reference range for COVID PCR
# Not intended for clinical interpretation
        "COVID_PCR": ReferenceRange(minimum=0.0,maximum=1.0),
        "T4": ReferenceRange(minimum=1.0, maximum=2.0),
        "TSH": ReferenceRange(minimum=0.5, maximum=4.0),
    }

    @classmethod
    def evaluate_metric(cls, metric_name: str, value: float, unit: str) -> TestResultMetric:
        ref = cls.REFERENCE_RANGES.get(metric_name)
        if not ref:
            raise ValidationError(f"Unknown metric: {metric_name}")

        eval_result = MetricEvaluation.NORMAL
        if ref.critical_minimum is not None and value <= ref.critical_minimum:
            eval_result = MetricEvaluation.CRITICAL
        elif ref.critical_maximum is not None and value >= ref.critical_maximum:
            eval_result = MetricEvaluation.CRITICAL
        elif value < ref.minimum:
            eval_result = MetricEvaluation.LOW
        elif value > ref.maximum:
            eval_result = MetricEvaluation.HIGH

        return TestResultMetric(
            metric_name=metric_name,
            measured_value=value,
            unit=unit,
            evaluation=eval_result
        )

    @classmethod
    def compile_report(cls, sample: BiologicalSample, raw_readings: Dict[str, tuple], doctor_license: str) -> LabTestReport:
        if sample.status != SampleStatus.ACCEPTED:
            raise SampleQualityError("Cannot compile report on unaccepted biological sample.")

        report = LabTestReport(sample_id=sample.id, doctor_license=doctor_license)
        has_critical = False

        for metric_name, (value, unit) in raw_readings.items():
            metric_res = cls.evaluate_metric(metric_name, value, unit)
            report.metrics[metric_name] = metric_res
            if metric_res.evaluation == MetricEvaluation.CRITICAL:
                has_critical = True

        report.flagged_urgent = has_critical
        return report
