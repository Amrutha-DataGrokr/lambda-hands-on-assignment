def is_fibonacci(n):
    a,b=0,1
    while a<n:
        a,b=b,a+b
    return a==n
def lambda_handler(event, context):
    number=int(event["number"])
    return {
        "number":number,
        "is_fibonacci":is_fibonacci(number)
    }