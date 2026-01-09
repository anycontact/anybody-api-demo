#!/usr/bin/env python3
"""
Example: Lead Enrichment with Anybody.com API

Enrich your leads from LinkedIn URLs or name+company to get
verified emails and phone numbers.

Get your API key at: https://anybody.com/app/settings
Full documentation: https://anybody.com/api/docs/
"""

import os
import time
from anybody_client import AnybodyClient, AnybodyAPIError

api_key = os.environ.get("ANYBODY_API_KEY", "your_api_key_here")
client = AnybodyClient(api_key=api_key)


def enrich_from_linkedin():
    """Enrich contacts using their LinkedIn profile URLs"""
    print("Enriching contacts from LinkedIn URLs...")

    contacts = [
        {"linkedin_url": "https://linkedin.com/in/satyanadella"},
        {"linkedin_url": "https://linkedin.com/in/sundarpichai"},
    ]

    try:
        job = client.enrich_contacts(contacts)
        job_id = job["job_id"]

        print(f"Enrichment job started: {job_id}")
        print(f"Processing {len(contacts)} LinkedIn profiles...")

        # Wait for enrichment to complete
        return wait_for_enrichment(job_id)

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


def enrich_from_name_company():
    """Enrich contacts using name and company domain"""
    print("\nEnriching contacts from name + company...")

    contacts = [
        {
            "first_name": "John",
            "last_name": "Smith",
            "company_domain": "salesforce.com"
        },
        {
            "first_name": "Sarah",
            "last_name": "Johnson",
            "company_domain": "hubspot.com"
        }
    ]

    try:
        job = client.enrich_contacts(contacts)
        job_id = job["job_id"]

        print(f"Enrichment job started: {job_id}")
        print(f"Processing {len(contacts)} contacts...")

        return wait_for_enrichment(job_id)

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


def wait_for_enrichment(job_id: str, max_attempts: int = 30):
    """Poll for enrichment job completion"""
    print("Waiting for enrichment results...")

    for attempt in range(max_attempts):
        try:
            status = client.get_enrichment_status(job_id)

            processed = status.get("processed", 0)
            total = status.get("total", 1)
            job_status = status.get("status", "processing")

            print(f"  Progress: {processed}/{total} | Status: {job_status}")

            if job_status == "completed":
                print("\nEnrichment complete!")
                print_enrichment_results(status)
                return status

            if job_status == "failed":
                print(f"\nEnrichment failed: {status.get('error_message', 'Unknown error')}")
                return status

            time.sleep(2)

        except AnybodyAPIError as e:
            print(f"Error checking status: {e.message}")
            return None

    print(f"\nJob still processing. Check later with job ID: {job_id}")
    return None


def print_enrichment_results(status: dict):
    """Display enrichment results"""
    print("\n" + "=" * 60)
    print("Enrichment Results")
    print("=" * 60)

    results = status.get("results", [])

    for result in results:
        print(f"\nContact: {result.get('full_name', 'Unknown')}")
        print(f"Status: {result.get('match_status', 'unknown')}")

        if result.get("match_status") == "matched":
            print(f"Title: {result.get('job_title', 'N/A')}")
            print(f"Company: {result.get('company', 'N/A')}")

            if result.get("emails"):
                print("Emails:")
                for email in result["emails"]:
                    print(f"  - {email.get('email')} ({email.get('type', 'work')})")

            if result.get("phones"):
                print("Phones:")
                for phone in result["phones"]:
                    print(f"  - {phone.get('number')} ({phone.get('type', 'mobile')})")

        print("-" * 40)

    # Summary
    matched = status.get("matched", 0)
    not_found = status.get("not_found", 0)
    failed = status.get("failed", 0)

    print(f"\nSummary:")
    print(f"  Matched: {matched}")
    print(f"  Not Found: {not_found}")
    print(f"  Failed: {failed}")


def bulk_enrichment_from_csv():
    """
    Example: Enrich leads from a CSV file

    This demonstrates how you might process a CSV of LinkedIn URLs
    or name+company combinations.
    """
    print("\nBulk Enrichment Example (CSV workflow)...")

    # Simulated CSV data
    csv_leads = [
        {"first_name": "Alice", "last_name": "Brown", "company": "stripe.com"},
        {"first_name": "Bob", "last_name": "Wilson", "company": "shopify.com"},
        {"first_name": "Carol", "last_name": "Davis", "company": "twilio.com"},
    ]

    # Convert to API format
    contacts = [
        {
            "first_name": lead["first_name"],
            "last_name": lead["last_name"],
            "company_domain": lead["company"]
        }
        for lead in csv_leads
    ]

    print(f"Prepared {len(contacts)} leads for enrichment")

    try:
        job = client.enrich_contacts(contacts)
        print(f"Job ID: {job['job_id']}")
        print("Use this ID to check status and retrieve results")

        # In production, you might save the job_id and check later
        # rather than waiting synchronously
        return job

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


if __name__ == "__main__":
    print("=" * 60)
    print("Anybody.com API - Lead Enrichment Examples")
    print("Get your API key at: https://anybody.com/app/settings")
    print("=" * 60)

    # Example 1: Enrich from LinkedIn URLs
    # enrich_from_linkedin()

    # Example 2: Enrich from name + company
    # enrich_from_name_company()

    # Example 3: Bulk enrichment workflow
    bulk_enrichment_from_csv()

    print("\n" + "=" * 60)
    print("Start finding verified B2B leads at: https://anybody.com")
    print("=" * 60)
