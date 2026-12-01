import json
import os
import re
import boto3

sns = boto3.client("sns")
TOPIC_ARN = os.environ.get("SNS_TOPIC_ARN", "")
ALLOWED_ORIGIN = os.environ.get("ALLOWED_ORIGIN", "*")

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _response(status, body):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": ALLOWED_ORIGIN,
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "POST,OPTIONS",
        },
        "body": json.dumps(body),
    }


def lambda_handler(event, context):
    # Handle CORS preflight
    method = (
        event.get("requestContext", {}).get("http", {}).get("method")
        or event.get("httpMethod", "")
    )
    if method == "OPTIONS":
        return _response(200, {"message": "OK"})

    try:
        data = json.loads(event.get("body") or "{}")
    except json.JSONDecodeError:
        return _response(400, {"error": "Invalid JSON"})

    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip()
    message = str(data.get("message", "")).strip()

    if not name or not email or not message:
        return _response(400, {"error": "Name, email and message are required"})
    if not EMAIL_RE.match(email):
        return _response(400, {"error": "Invalid email address"})
    if len(message) > 2000:
        return _response(400, {"error": "Message too long (max 2000 characters)"})

    body = f"New contact form submission\n\nName: {name}\nEmail: {email}\n\nMessage:\n{message}"

    try:
        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject=f"New Contact Form Message from {name}"[:100],
            Message=body,
        )
    except Exception as exc:  # noqa: BLE001
        print(f"SNS publish failed: {exc}")
        return _response(500, {"error": "Could not send message. Try again later."})

    return _response(200, {"message": "Thank you! Your message has been sent."})
