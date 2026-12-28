class LaboratoryException(Exception):
    """Base domain exception for laboratory system."""
    pass

class ValidationError(LaboratoryException):
    pass

class SampleQualityError(LaboratoryException):
    pass
