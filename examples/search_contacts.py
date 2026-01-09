#!/usr/bin/env python3
"""
Example: Search for B2B Contacts with Anybody.com API

This example shows how to search for decision-makers and export their contact data.

Get your API key at: https://anybody.com/app/settings
Full documentation: https://anybody.com/api/docs/
"""

import os
from anybody_client import AnybodyClient, AnybodyAPIError

# Initialize the client with your API key
api_key = os.environ.get("ANYBODY_API_KEY", "your_api_key_here")
client = AnybodyClient(api_key=api_key)


def search_ctos_in_tech():
    """Find CTOs at technology companies in San Francisco"""
    print("Searching for CTOs at tech companies in San Francisco...")

    try:
        results = client.search_people(
            job_title="CTO",
            location="San Francisco, CA",
            email_filter="verified_email",
            limit=10
        )

        print(f"\nFound {results['count']} CTOs with verified emails\n")

        for contact in results["results"]:
            print(f"Name: {contact.get('full_name', 'N/A')}")
            print(f"Title: {contact.get('job_title', 'N/A')}")
            print(f"Company: {contact.get('current_company', 'N/A')}")
            print(f"Location: {contact.get('location', 'N/A')}")
            print("-" * 40)

        return results

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


def semantic_search_example():
    """Use AI-powered semantic search to find specific personas"""
    print("\nSemantic Search: Marketing leaders at AI startups...")

    try:
        results = client.search_people(
            search="VP of Marketing at Series A AI companies",
            limit=5
        )

        print(f"Found {results['count']} matching contacts\n")

        for contact in results["results"]:
            print(f"- {contact.get('full_name')}: {contact.get('job_title')} at {contact.get('current_company')}")

        return results

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


def get_contact_details(person_id: str):
    """Reveal full contact details including email and phone"""
    print(f"\nGetting details for contact {person_id}...")

    try:
        contact = client.get_person(person_id)

        print(f"\nFull Profile:")
        print(f"Name: {contact.get('full_name')}")
        print(f"Title: {contact.get('job_title')}")
        print(f"Company: {contact.get('current_company')}")

        # Emails (requires credits)
        if contact.get("emails"):
            print("\nEmails:")
            for email in contact["emails"]:
                status = email.get("verification_status", "unknown")
                print(f"  - {email.get('email')} ({status})")

        # Phone numbers (requires credits)
        if contact.get("phones"):
            print("\nPhones:")
            for phone in contact["phones"]:
                print(f"  - {phone.get('number')} ({phone.get('type', 'mobile')})")

        return contact

    except AnybodyAPIError as e:
        print(f"API Error: {e.message}")
        return None


if __name__ == "__main__":
    print("=" * 60)
    print("Anybody.com API - Contact Search Examples")
    print("Get your API key at: https://anybody.com/app/settings")
    print("=" * 60)

    # Example 1: Search by job title and location
    search_ctos_in_tech()

    # Example 2: AI-powered semantic search
    semantic_search_example()

    # Example 3: Get full contact details (uncomment with a real ID)
    # get_contact_details("contact_id_here")

    print("\n" + "=" * 60)
    print("For more examples, visit: https://anybody.com/api/docs/")
    print("=" * 60)
