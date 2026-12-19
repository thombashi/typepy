"""
.. codeauthor:: Tsuyoshi Hombashi <tsuyoshi.hombashi@gmail.com>
"""

import decimal
import math


def is_integer(value):
    if isinstance(value, decimal.Decimal):
        return value.is_finite() and value == value.to_integral_value()

    return float(value).is_integer()


def isstring(value):
    return isinstance(value, (str, bytes))


def isinf(value):
    try:
        return decimal.Decimal(value).is_infinite()
    except OverflowError:
        return True
    except TypeError:
        return False
    except (ValueError, decimal.InvalidOperation):
        return False


def isnan(value):
    try:
        return math.isnan(value)
    except (TypeError, OverflowError):
        return False
