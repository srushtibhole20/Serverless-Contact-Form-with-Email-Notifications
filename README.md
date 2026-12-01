# Serverless Contact Form with Email Notifications

A fully serverless contact form on AWS. Visitors submit a form on a static page, and the site owner receives an **instant email alert** through **Amazon SNS** — no servers to manage.

## Architecture

```
Browser (static HTML/JS)
        │  POST /contact (JSON)
        ▼
Amazon API Gateway (HTTP API)
        │
        ▼
AWS Lambda (Python 3.12)  ── validates input
        │  sns:Publish
        ▼
Amazon SNS Topic ──► Email subscription ──► Owner's inbox
```

## Features
- Serverless backend: API Gateway + Lambda + SNS
- Real-time email alerts to the owner via SNS
- Server-side validation (required fields, email format, message length)
- CORS-enabled API for use from any static host (S3, GitHub Pages, etc.)
- Infrastructure as Code with AWS SAM (one-command deploy)
- Least-privilege IAM (Lambda can only publish to one topic)
- Unit tests for the Lambda handler

## Tech Stack
AWS Lambda · Amazon API Gateway · Amazon SNS · IAM · CloudWatch · AWS SAM · Python 3.12 · HTML/CSS/JavaScript

## Project Structure
```
├── frontend/            # Static contact form (HTML, CSS, JS)
├── lambda/              # Lambda function + unit tests
├── template.yaml        # AWS SAM / CloudFormation template
├── iam-policy.json      # Least-privilege policy reference (manual setup)
└── docs/MANUAL_SETUP.md # Console-based setup steps
```

## Deploy with AWS SAM (recommended)
Prerequisites: AWS account, AWS CLI configured, [AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html).

```bash
sam build
sam deploy --guided --parameter-overrides NotificationEmail=you@example.com
```

1. After deploy, **confirm the subscription email** AWS SNS sends to your inbox (required, or no alerts arrive).
2. Copy the `ApiUrl` from the stack outputs.
3. Paste it into `API_URL` in `frontend/script.js`.
4. Open `frontend/index.html` or host the `frontend/` folder on S3 / GitHub Pages.

## Manual setup (AWS Console)
See [docs/MANUAL_SETUP.md](docs/MANUAL_SETUP.md).

## Run tests
```bash
pip install boto3
python lambda/test_lambda.py
```

## Sample API request
```bash
curl -X POST https://YOUR_API_ID.execute-api.REGION.amazonaws.com/contact \
  -H "Content-Type: application/json" \
  -d '{"name":"Asha","email":"asha@example.com","message":"Hello!"}'
```

## Security notes
- Lock `ALLOWED_ORIGIN` (Lambda env var) and API CORS to your real domain in production.
- Consider API Gateway throttling or AWS WAF to prevent spam.

## Future improvements
- Store submissions in DynamoDB
- Add reCAPTCHA / honeypot spam protection
- Send an auto-reply to the visitor using Amazon SES

## Author
Your Name — [GitHub](https://github.com/your-username)
