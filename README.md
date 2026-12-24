# AWS Lambda Hands-On Assignment

This project contains two simple AWS Lambda functions written in Python.

## Country Time

**Location:** `country_time/country_time.py`

Returns the current local time for a supported location.

Example event:

```json
{
  "country": "india"
}
```

Supported locations:

- `india`
- `singapore`
- `australia`
- `new york usa`

Example response:

```json
{
  "location": "India",
  "current_time": "2026-12-24 12:37:25"
}
```

## Fibonacci Check

**Location:** `fibonacci/fibonacci_function.py`

Checks whether a number is a Fibonacci number.

Example event:

```json
{
  "number": 22
}
```

Example response:

```json
{
  "number": 22,
  "is_fibonacci": false
}
```


