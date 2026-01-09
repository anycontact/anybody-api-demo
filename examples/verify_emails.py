#!/usr/bin/env python3
"""
Example: Email Verification with Anybody.com API

Verify email addresses in real-time with SMTP validation,
catch-all detection, and disposable email filtering.

Get your API key at: https://anybody.com/app/settings
Full documentation: https://anybody.com/api/docs/
"""

import os
import time
from anybody_client import AnybodyClient, AnybodyAPIError

api_key = os.environ.get("ANYBODY_API_KEY", "your_api_key_here")
client = AnybodyClient(api_key=api_key)


def verify_single_email():
    """Verify a single email address"""
    print("Verifying single email address...")

    emails = ["test@example.com"]

    try:
        result = client.verify_emails(emails)

        print(f"\nCredits used: {result.get('credits_used', 0)}")

        for email_result in result.get("results", []):
            print(f"\nEmail: {email_result['address']}")
            print(f"Status: {email_result['status']}")
            print(f"Sub-status: {email_result.get('sub_status', 'N/A')}")
            print(f"MX Record: {email_result.get('mx_record', 'N/A')}")
            print(f"SMTP Provider: {email_result.get('smtp_provider', 'Unknown')}")
            print(f"Catch-all: {email_result.get('is_catch_all', False)}")
            print(f"Free Email: {email_result.get('free_email', False)}")

        return result

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


def verify_email_batch():
    """Verify multiple email addresses in one request"""
    print("\nVerifying batch of emails...")

    emails = [
        "john@gmail.com",
        "jane@company.com",
        "test@invalid-domain-12345.com",
        "support@microsoft.com"
    ]

    try:
        result = client.verify_emails(emails)

        print(f"\nTotal emails: {len(emails)}")
        print(f"Credits used: {result.get('credits_used', 0)}")
        print("\nResults:")
        print("-" * 60)

        for email_result in result.get("results", []):
            status_emoji = {
                "valid": "OK",
                "invalid": "XX",
                "catch-all": "CA",
                "unknown": "??"
            }.get(email_result["status"], "??")

            print(f"[{status_emoji}] {email_result['address']}: {email_result['status']}")

        # Handle any pending verifications
        pending = result.get("pending", [])
        if pending:
            print(f"\n{len(pending)} emails still pending verification...")

        return result

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


def bulk_verify_large_list():
    """
    Bulk verify a large list of emails (up to 2,000 per request)
    Returns a task ID for async processing
    """
    print("\nSubmitting bulk verification job...")

    # Example: Large email list
    emails = [f"user{i}@example.com" for i in range(100)]

    try:
        # Submit the bulk job
        job = client.bulk_verify_emails(emails)

        task_id = job["task_id"]
        print(f"Job submitted! Task ID: {task_id}")
        print(f"Total emails: {job.get('total_emails', len(emails))}")

        # Poll for results
        print("\nWaiting for results...")
        max_attempts = 30

        for attempt in range(max_attempts):
            status = client.get_bulk_verification_status(task_id)

            print(f"  Status: {status['status']} | Progress: {status.get('processed', 0)}/{status.get('total', len(emails))}")

            if status["status"] == "completed":
                print("\nVerification complete!")
                print(f"Valid: {status.get('valid_count', 0)}")
                print(f"Invalid: {status.get('invalid_count', 0)}")
                print(f"Catch-all: {status.get('catch_all_count', 0)}")
                print(f"Unknown: {status.get('unknown_count', 0)}")
                return status

            if status["status"] == "failed":
                print(f"\nJob failed: {status.get('error_message', 'Unknown error')}")
                return status

            time.sleep(2)

        print("\nJob still processing. Check back later with task ID:", task_id)
        return None

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


def categorize_email_list():
    """Verify and categorize emails by deliverability"""
    print("\nCategorizing email list by deliverability...")

    emails = [
        "valid@gmail.com",
        "ceo@company.com",
        "noreply@catchall-domain.com",
        "bounce@invalid.test"
    ]

    try:
        result = client.verify_emails(emails)

        # Categorize results
        categories = {
            "valid": [],
            "invalid": [],
            "catch-all": [],
            "unknown": []
        }

        for email_result in result.get("results", []):
            status = email_result["status"]
            if status in categories:
                categories[status].append(email_result["address"])

        print("\nEmail Deliverability Report:")
        print("=" * 40)

        for category, email_list in categories.items():
            print(f"\n{category.upper()} ({len(email_list)}):")
            for email in email_list:
                print(f"  - {email}")

        # Recommendation
        safe_to_send = len(categories["valid"])
        risky = len(categories["catch-all"]) + len(categories["unknown"])
        do_not_send = len(categories["invalid"])

        print("\n" + "=" * 40)
        print("Recommendations:")
        print(f"  Safe to send: {safe_to_send} emails")
        print(f"  Send with caution: {risky} emails")
        print(f"  Do not send: {do_not_send} emails")

        return categories

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


if __name__ == "__main__":
    print("=" * 60)
    print("Anybody.com API - Email Verification Examples")
    print("Get your API key at: https://anybody.com/app/settings")
    print("=" * 60)

    # Example 1: Single email verification
    verify_single_email()

    # Example 2: Batch verification
    verify_email_batch()

    # Example 3: Categorize emails
    categorize_email_list()

    # Example 4: Bulk verification (uncomment to test)
    # bulk_verify_large_list()

    print("\n" + "=" * 60)
    print("Learn more at: https://anybody.com")
    print("=" * 60)
