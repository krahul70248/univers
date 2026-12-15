from univers.version_range import IntdotVersionRange
from univers.versions import IntdotVersion


def test_multi_digit_components():
    assert IntdotVersion("10.0") > IntdotVersion("2.0")
    assert IntdotVersion("1.10") > IntdotVersion("1.9")


def test_components_of_different_lengths():
    assert IntdotVersion("1.2") < IntdotVersion("10.0")
    assert IntdotVersion("1.0") <= IntdotVersion("1")
    assert IntdotVersion("1") < IntdotVersion("1.0.1")


def test_multi_digit_range_membership():
    below_two = IntdotVersionRange.from_string("vers:intdot/<2.0")
    assert IntdotVersion("1.10") in below_two
    assert IntdotVersion("10.0") not in below_two
