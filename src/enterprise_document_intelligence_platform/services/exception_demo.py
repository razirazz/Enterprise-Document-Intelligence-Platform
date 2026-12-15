import logging

logger = logging.getLogger(__name__)

def safe_division(dividend: float, divisor: float) -> dict:
    try: 
        result = dividend / divisor 
        return {
            "success": True,
            "result": result,
        }
    except ZeroDivisionError:
        logger.exception("Division by zero attempted: numerator=%s, denominator=%s", dividend, divisor)
        return {
            "success": False,
            "error": "Cannot divide by zero",
        }