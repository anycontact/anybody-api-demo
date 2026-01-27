#!/usr/bin/env python3
"""
Example: Lead Enrichment with Anybody.com API

Enrich your leads from LinkedIn URLs or name+company to get
verified emails and phone numbers.

This is the primary use case for the Anybody.com API - take a list of
leads (from a CSV, CRM export, or LinkedIn Sales Navigator) and get
their verified contact information.

Get your API key at: https://anybody.com/app/settings
Full documentation: https://anybody.com/api/docs/
"""

import os
import sys
import time

# Add parent directory to path to import the client
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from anybody_client import AnybodyClient, AnybodyAPIError

api_key = os.environ.get("ANYBODY_API_KEY", "your_api_key_here")
client = AnybodyClient(api_key=api_key)


def enrich_from_linkedin():
    """
    EXAMPLE 1: Enrich contacts using LinkedIn profile URLs

    This is perfect for leads exported from LinkedIn Sales Navigator
    or scraped from LinkedIn profiles. Just provide the profile URL
    and get back verified emails and phone numbers.
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 1: LinkedIn URL Enrichment")
    print("=" * 60)

    contacts = [
        {"linkedin_url": "https://linkedin.com/in/satyanadella"},
        {"linkedin_url": "https://linkedin.com/in/sundarpichai"},
    ]

    print(f"Enriching {len(contacts)} LinkedIn profiles...")
    for c in contacts:
        print(f"  - {c['linkedin_url']}")

    try:
        # Create the enrichment job
        job = client.enrich_contacts(contacts, name="LinkedIn Enrichment Demo")
        job_id = job["id"]

        print(f"\nJob created successfully!")
        print(f"  Job ID: {job_id}")
        print(f"  Job name: {job['name']}")
        print(f"  Total contacts: {job['total']}")
        print(f"  List ID: {job['list_id']}")

        # Wait for enrichment to complete and show results
        return wait_and_show_results(job_id, job['list_id'])

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        if e.status_code == 402:
            print("  -> Upgrade your plan at https://anybody.com/app/billing")
        return None


def enrich_from_name_company():
    """
    EXAMPLE 2: Enrich contacts using name + company domain

    When you don't have LinkedIn URLs, you can enrich contacts using
    their first name, last name, and company domain. This is great for:
    - CRM data enrichment
    - Event attendee lists
    - Business card data
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Name + Company Enrichment")
    print("=" * 60)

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
        },
        {
            "first_name": "Michael",
            "last_name": "Chen",
            "company_domain": "stripe.com"
        }
    ]

    print(f"Enriching {len(contacts)} contacts by name + company...")
    for c in contacts:
        print(f"  - {c['first_name']} {c['last_name']} @ {c['company_domain']}")

    try:
        job = client.enrich_contacts(contacts, name="Name+Company Enrichment Demo")
        job_id = job["id"]

        print(f"\nJob created successfully!")
        print(f"  Job ID: {job_id}")
        print(f"  Job name: {job['name']}")
        print(f"  Total contacts: {job['total']}")
        print(f"  List ID: {job['list_id']}")

        return wait_and_show_results(job_id, job['list_id'])

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


def enrich_mixed_data():
    """
    EXAMPLE 3: Mixed enrichment (LinkedIn URLs + name/company)

    You can mix both approaches in a single job! This is useful when
    you have partial data - some leads have LinkedIn URLs, others just
    have names and companies.
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Mixed Data Enrichment")
    print("=" * 60)

    contacts = [
        # LinkedIn URL
        {"linkedin_url": "https://linkedin.com/in/jeffweiner08"},
        # Name + company
        {
            "first_name": "Brian",
            "last_name": "Chesky",
            "company_domain": "airbnb.com"
        },
        # Another LinkedIn URL
        {"linkedin_url": "https://linkedin.com/in/raborwankar"},
    ]

    print(f"Enriching {len(contacts)} contacts (mixed data)...")

    try:
        job = client.enrich_contacts(contacts, name="Mixed Enrichment Demo")
        job_id = job["id"]

        print(f"\nJob created: {job_id}")
        print(f"  Total contacts: {job['total']}")
        print(f"  List ID: {job['list_id']}")

        return wait_and_show_results(job_id, job['list_id'])

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


def bulk_enrichment_from_csv():
    """
    EXAMPLE 4: Bulk enrichment workflow (CSV import simulation)

    This shows how you might process a larger CSV file of leads.
    In production, you would:
    1. Read leads from a CSV file
    2. Submit the enrichment job
    3. Poll for completion (or use webhooks)
    4. Export the enriched results
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Bulk CSV Enrichment Workflow")
    print("=" * 60)

    # Simulated CSV data (in real usage, read from a file)
    csv_leads = [
        {"first_name": "Alice", "last_name": "Brown", "company": "stripe.com"},
        {"first_name": "Bob", "last_name": "Wilson", "company": "shopify.com"},
        {"first_name": "Carol", "last_name": "Davis", "company": "twilio.com"},
        {"first_name": "David", "last_name": "Lee", "company": "datadog.com"},
        {"first_name": "Emma", "last_name": "Taylor", "company": "figma.com"},
    ]

    # Convert CSV format to API format
    contacts = [
        {
            "first_name": lead["first_name"],
            "last_name": lead["last_name"],
            "company_domain": lead["company"]
        }
        for lead in csv_leads
    ]

    print(f"Prepared {len(contacts)} leads for enrichment:")
    for c in contacts:
        print(f"  - {c['first_name']} {c['last_name']} @ {c['company_domain']}")

    try:
        job = client.enrich_contacts(contacts, name="CSV Bulk Enrichment")

        print(f"\nBulk job submitted!")
        print(f"  Job ID: {job['id']}")
        print(f"  Job name: {job['name']}")
        print(f"  Total contacts: {job['total']}")
        print(f"  List ID: {job['list_id']}")
        print(f"  Created at: {job['created_at']}")

        print("\nIn production, you might:")
        print("  1. Save the job ID to your database")
        print("  2. Set up a webhook to receive completion notifications")
        print("  3. Or poll the status endpoint periodically")

        return wait_and_show_results(job['id'], job['list_id'])

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


def wait_and_show_results(job_id: int, list_id: int, max_attempts: int = 60):
    """
    Poll for enrichment job completion and display results.

    In production, consider using webhooks instead of polling.
    """
    print("\nWaiting for enrichment to complete...")

    for attempt in range(max_attempts):
        try:
            status = client.get_enrichment_status(job_id)

            job_status = status.get("status", "processing")
            processed = status.get("processed", 0)
            total = status.get("total", 1)
            matched = status.get("matched", 0)

            # Show progress
            progress = (processed / total * 100) if total > 0 else 0
            print(f"  [{progress:5.1f}%] {processed}/{total} processed | {matched} matched | Status: {job_status}")

            if job_status == "completed":
                print("\nEnrichment complete!")
                print_job_summary(status)
                fetch_and_display_results(list_id)
                return status

            if job_status == "failed":
                print(f"\nEnrichment failed: {status.get('error_message', 'Unknown error')}")
                return status

            time.sleep(2)

        except AnybodyAPIError as e:
            print(f"Error checking status: {e.message}")
            return None

    print(f"\nJob still processing after {max_attempts * 2} seconds.")
    print(f"Check status later with job ID: {job_id}")
    return None


def print_job_summary(status: dict):
    """Display enrichment job summary statistics."""
    print("\n" + "-" * 40)
    print("Job Summary")
    print("-" * 40)
    print(f"  Total:     {status.get('total', 0)}")
    print(f"  Processed: {status.get('processed', 0)}")
    print(f"  Matched:   {status.get('matched', 0)}")
    print(f"  Not Found: {status.get('not_found', 0)}")
    print(f"  Failed:    {status.get('failed', 0)}")

    if status.get('started_at'):
        print(f"  Started:   {status['started_at']}")
    if status.get('completed_at'):
        print(f"  Completed: {status['completed_at']}")


def fetch_and_display_results(list_id: int, limit: int = 10):
    """Fetch and display enriched contact data from the list."""
    print("\n" + "-" * 40)
    print("Enriched Contact Data")
    print("-" * 40)

    try:
        results = client.get_list_contents(list_id, limit=limit)
        contacts = results.get('results', [])

        if not contacts:
            print("  No contacts found in list.")
            return

        for i, contact in enumerate(contacts, 1):
            print(f"\n[{i}] {contact.get('full_name', contact.get('name', 'Unknown'))}")

            if contact.get('job_title'):
                print(f"    Title: {contact['job_title']}")

            company = contact.get('current_company_new') or contact.get('current_company')
            if company:
                if isinstance(company, dict):
                    print(f"    Company: {company.get('name', 'N/A')}")
                else:
                    print(f"    Company: {company}")

            # Display emails
            emails = contact.get('business_emails', []) or contact.get('emails', [])
            if emails:
                print("    Emails:")
                for email in emails[:3]:  # Show up to 3 emails
                    if isinstance(email, dict):
                        addr = email.get('email', email.get('address', 'N/A'))
                        status = email.get('verification_status', email.get('status', ''))
                        print(f"      - {addr} ({status})" if status else f"      - {addr}")
                    else:
                        print(f"      - {email}")

            # Display phone numbers
            phones = contact.get('mobile_phones', []) or contact.get('phones', [])
            if phones:
                print("    Phones:")
                for phone in phones[:2]:  # Show up to 2 phones
                    if isinstance(phone, dict):
                        number = phone.get('number', phone.get('phone', 'N/A'))
                        ptype = phone.get('type', '')
                        print(f"      - {number} ({ptype})" if ptype else f"      - {number}")
                    else:
                        print(f"      - {phone}")

            # LinkedIn URL
            linkedin = contact.get('person_linkedin_url') or contact.get('linkedin_url')
            if linkedin:
                print(f"    LinkedIn: {linkedin}")

        total = results.get('count', len(contacts))
        if total > limit:
            print(f"\n... and {total - limit} more contacts in the list")

    except AnybodyAPIError as e:
        print(f"  Error fetching results: {e.message}")


def check_existing_job(job_id: int):
    """
    Utility: Check the status of an existing enrichment job.

    Use this to check on a job you submitted earlier.
    """
    print(f"\nChecking status of job {job_id}...")

    try:
        status = client.get_enrichment_status(job_id)
        print_job_summary(status)

        if status.get('status') == 'completed' and status.get('list_id'):
            fetch_and_display_results(status['list_id'])

        return status

    except AnybodyAPIError as e:
        print(f"Error: {e.message}")
        return None


if __name__ == "__main__":
    print("=" * 60)
    print("Anybody.com API - Lead Enrichment Examples")
    print("=" * 60)
    print("\nThe enrichment API lets you find verified emails and phone")
    print("numbers for your leads using LinkedIn URLs or name+company.\n")
    print("Get your API key at: https://anybody.com/app/settings")

    if api_key == "your_api_key_here":
        print("\n[!] Set your API key:")
        print("    export ANYBODY_API_KEY='your_api_key_here'\n")

    # Run the examples
    # Uncomment the ones you want to test:

    # Example 1: Enrich from LinkedIn URLs
    # enrich_from_linkedin()

    # Example 2: Enrich from name + company
    enrich_from_name_company()

    # Example 3: Mixed data (LinkedIn + name/company)
    # enrich_mixed_data()

    # Example 4: Bulk CSV workflow
    # bulk_enrichment_from_csv()

    # Utility: Check an existing job by ID
    # check_existing_job(123)

    print("\n" + "=" * 60)
    print("Start finding verified B2B leads at: https://anybody.com")
    print("API Documentation: https://anybody.com/api/docs/")
    print("=" * 60)
