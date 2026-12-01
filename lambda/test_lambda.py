"""Run locally: python lambda/test_lambda.py  (needs boto3 installed)"""
import json
import os
import sys
import unittest
from unittest.mock import patch

os.environ.setdefault("AWS_DEFAULT_REGION", "us-east-1")
os.environ["SNS_TOPIC_ARN"] = "arn:aws:sns:us-east-1:123456789012:test"
sys.path.insert(0, os.path.dirname(__file__))
import lambda_function as lf  # noqa: E402


def event(payload):
    return {"httpMethod": "POST", "body": json.dumps(payload)}


class ContactFormTests(unittest.TestCase):
    def test_missing_fields(self):
        self.assertEqual(lf.lambda_handler(event({"name": "A"}), None)["statusCode"], 400)

    def test_bad_email(self):
        r = lf.lambda_handler(event({"name": "A", "email": "x", "message": "hi"}), None)
        self.assertEqual(r["statusCode"], 400)

    def test_success(self):
        with patch.object(lf.sns, "publish", return_value={}) as pub:
            r = lf.lambda_handler(event({"name": "A", "email": "a@b.com", "message": "hi"}), None)
        self.assertEqual(r["statusCode"], 200)
        pub.assert_called_once()


if __name__ == "__main__":
    unittest.main()
