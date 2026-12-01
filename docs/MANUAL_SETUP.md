# Manual Setup via AWS Console

## 1. Create SNS topic
1. SNS → Topics → **Create topic** → Type: *Standard* → Name: `contact-form-notifications`.
2. Create subscription → Protocol: *Email* → Endpoint: your email.
3. Open the confirmation email and click **Confirm subscription**.
4. Copy the Topic ARN.

## 2. Create Lambda function
1. Lambda → **Create function** → Author from scratch → Name: `contact-form-handler`, Runtime: Python 3.12.
2. Paste the code from `lambda/lambda_function.py`.
3. Configuration → Environment variables: `SNS_TOPIC_ARN` = your topic ARN.
4. Configuration → Permissions → role → attach the policy from `iam-policy.json` (replace the ARN).

## 3. Create API Gateway (HTTP API)
1. API Gateway → **Create API** → HTTP API → Add integration: Lambda `contact-form-handler`.
2. Route: `POST /contact`.
3. CORS: allow origin `*` (or your domain), methods `POST, OPTIONS`, header `Content-Type`.
4. Deploy and copy the **Invoke URL**.

## 4. Connect the frontend
Set `API_URL` in `frontend/script.js` to `<Invoke URL>/contact`, then open `frontend/index.html`.

## 5. Test
Submit the form. You should receive an email within seconds. Check CloudWatch Logs if not.
