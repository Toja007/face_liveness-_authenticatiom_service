from dataclasses import dataclass


@dataclass
class QualityResult:

    passed: bool

    blur: float

    brightness: float

    blur_passed: bool

    brightness_passed: bool