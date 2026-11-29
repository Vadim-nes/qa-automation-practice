from enum import StrEnum
from dataclasses import dataclass

class Status(StrEnum):
    PASSED = "passed"
    FAILED = "failed"

@dataclass(frozen = True)
class TestResult:
    __test__ = False

    name: str
    status: str
    duration: float

    def is_passed(self):
        return self.status == Status.PASSED

    def __str__(self):
        return f"{self.name}: {self.status} ({self.duration} s)"
    def __repr__(self):
        return f"name = {self.name}, status = {self.status}, duration = {self.duration} s"

    def is_slow(self, limit=2.0):
        return self.duration > limit

@dataclass(frozen = True)
class FailedResult(TestResult):

    error_message: str

    def __str__(self):
        original = super().__str__()
        return  f"original: {original} + added a custom line {self.error_message}"