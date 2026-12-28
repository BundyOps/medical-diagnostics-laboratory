import pytest
from models import BiologicalSample, BiologicalSampleType, SampleStatus

@pytest.fixture
def fresh_blood_sample():
    return BiologicalSample(
        patient_id="PAT-404",
        sample_type=BiologicalSampleType.BLOOD,
        volume_ml=4.0,
        is_hemolyzed=False,
        status=SampleStatus.COLLECTED
    )
