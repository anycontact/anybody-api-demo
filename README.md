# Anybody.com API - Python Client for B2B Lead Enrichment

[![Python Version](https://img.shields.io/pypi/pyversions/anybody-api)](https://pypi.org/project/anybody-api/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Enrich your leads with verified B2B contact data using the [Anybody.com](https://anybody.com) API.**

Transform LinkedIn URLs or name+company combinations into verified emails and phone numbers. Perfect for sales teams, recruiters, and marketers who need accurate B2B contact data.

## Lead Enrichment - Primary Use Case

The most common use case for the Anybody.com API is **lead enrichment** - taking a list of prospects and finding their verified contact information.

### Quick Example: Enrich Leads

```python
from anybody_client import AnybodyClient

client = AnybodyClient(api_key="your_api_key")

# Enrich from LinkedIn URLs
job = client.enrich_contacts([
    {"linkedin_url": "https://linkedin.com/in/satyanadella"},
    {"linkedin_url": "https://linkedin.com/in/sundarpichai"},
], name="Sales Prospects Q1")

print(f"Job started: {job['id']}")

# Or enrich from name + company domain
job = client.enrich_contacts([
    {"first_name": "John", "last_name": "Doe", "company_domain": "salesforce.com"},
    {"first_name": "Jane", "last_name": "Smith", "company_domain": "hubspot.com"},
], name="Conference Leads")

# Check enrichment status
status = client.get_enrichment_status(job['id'])
print(f"Status: {status['status']}")
print(f"Matched: {status['matched']}/{status['total']}")

# Get enriched results from the list
results = client.get_list_contents(job['list_id'])
for contact in results['results']:
    print(f"{contact['full_name']}: {contact['business_emails']}")
```

### Enrichment Input Options

You can enrich contacts using either:

| Input Type | Required Fields | Best For |
|------------|-----------------|----------|
| LinkedIn URL | `linkedin_url` | Sales Navigator exports, LinkedIn scrapes |
| Name + Company | `first_name`, `last_name`, `company_domain` | CRM data, event attendees, business cards |

**Pro tip:** You can mix both input types in a single enrichment job!

### Enrichment Response

```json
{
  "id": 123,
  "name": "Sales Prospects Q1",
  "status": "completed",
  "total": 100,
  "processed": 100,
  "matched": 85,
  "not_found": 12,
  "failed": 3,
  "list_id": 456,
  "created_at": "2024-01-15T10:00:00Z",
  "completed_at": "2024-01-15T10:02:30Z"
}
```

## Features

- **Lead Enrichment** - Find verified emails and phones from LinkedIn URLs or name+company
- **Contact Search** - Search 200M+ B2B contacts by job title, company, location
- **Email Verification** - Real-time SMTP verification with catch-all detection
- **Company Database** - Access enriched company profiles with firmographics
- **Bulk Processing** - Enrich hundreds of leads or verify up to 2,000 emails per request

## Quick Start

### Installation

```bash
pip install requests
```

Or clone this repository:

```bash
git clone https://github.com/anycontact/anybody-api-demo.git
cd anybody-api-demo
pip install -r requirements.txt
```

### Get Your API Key

1. Sign up at [Anybody.com](https://anybody.com)
2. Go to [Settings](https://anybody.com/app/settings) to get your API key
3. Set it as an environment variable:

```bash
export ANYBODY_API_KEY="your_api_key_here"
```

### Run the Examples

```bash
# Lead enrichment examples (recommended starting point)
python examples/enrich_leads.py

# Contact search examples
python examples/search_contacts.py

# Email verification examples
python examples/verify_emails.py
```

## API Examples

### Enrich Leads from LinkedIn

```python
from anybody_client import AnybodyClient

client = AnybodyClient(api_key="your_api_key")

# Submit enrichment job
job = client.enrich_contacts([
    {"linkedin_url": "https://linkedin.com/in/johndoe"},
    {"linkedin_url": "https://linkedin.com/in/janesmith"},
], name="LinkedIn Prospects")

print(f"Job ID: {job['id']}, List ID: {job['list_id']}")

# Poll for completion
import time
while True:
    status = client.get_enrichment_status(job['id'])
    print(f"Progress: {status['processed']}/{status['total']}")

    if status['status'] == 'completed':
        break
    time.sleep(2)

# Get enriched contacts
results = client.get_list_contents(job['list_id'])
for contact in results['results']:
    print(f"Name: {contact['full_name']}")
    print(f"Emails: {contact.get('business_emails', [])}")
    print(f"Phones: {contact.get('mobile_phones', [])}")
```

### Enrich Leads from Name + Company

```python
# Perfect for CRM data enrichment
job = client.enrich_contacts([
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
], name="CRM Enrichment")

# The response includes a list_id for retrieving results
print(f"Results will be in list: {job['list_id']}")
```

### Search for B2B Contacts

```python
# Search by job title and location
ctos = client.search_people(
    job_title="CTO",
    location="San Francisco, CA",
    email_filter="verified_email",
    limit=25
)

print(f"Found {ctos['count']} CTOs with verified emails")

for contact in ctos['results']:
    print(f"{contact['full_name']} - {contact['current_company']}")

# AI-powered semantic search
marketers = client.search_people(
    search="VP of Marketing at Series A SaaS companies",
    email_filter="verified_email"
)
```

### Verify Email Addresses

```python
# Real-time email verification
result = client.verify_emails([
    "john@example.com",
    "jane@company.com"
])

for email in result['results']:
    print(f"{email['address']}: {email['status']}")
    # Output: john@example.com: valid

# Bulk verification (up to 2,000 emails)
job = client.bulk_verify_emails(large_email_list)
status = client.get_bulk_verification_status(job['task_id'])
```

### Search Companies

```python
companies = client.search_companies(
    search="AI startups",
    employee_count="10-50",
    location="Silicon Valley"
)

for company in companies['results']:
    print(f"{company['name']} - {company['industry']}")
```

## Email Verification Response

```json
{
  "address": "john@example.com",
  "status": "valid",
  "sub_status": "",
  "free_email": false,
  "mx_record": "mx.example.com",
  "mx_found": true,
  "smtp_provider": "google",
  "is_catch_all": false,
  "processed_at": "2024-01-15T10:30:00Z"
}
```

### Status Codes

| Status | Description |
|--------|-------------|
| `valid` | Email is deliverable |
| `invalid` | Email does not exist or is undeliverable |
| `catch-all` | Domain accepts all emails (risky) |
| `unknown` | Could not be verified |

## Error Handling

```python
from anybody_client import AnybodyClient, AnybodyAPIError

client = AnybodyClient(api_key="your_api_key")

try:
    job = client.enrich_contacts([...])
except AnybodyAPIError as e:
    if e.status_code == 402:
        print("Insufficient credits - upgrade at https://anybody.com/app/billing")
    elif e.status_code == 429:
        print("Rate limit exceeded - please wait")
    else:
        print(f"API Error: {e.message}")
```

## Rate Limits & Credits

- **Lead Enrichment**: Credits based on matched contacts
- **Contact Search**: Free tier includes daily search limits
- **Email/Phone Reveal**: Credits based on your plan
- **Email Verification**: 1 credit per email verified

Check your credit balance:

```python
user = client.get_current_user()
print(f"Credits remaining: {user['credits']}")
```

## API Documentation

Full API documentation is available at:

- **Swagger UI**: [https://anybody.com/api/swagger/](https://anybody.com/api/swagger/)
- **ReDoc**: [https://anybody.com/api/docs/](https://anybody.com/api/docs/)
- **OpenAPI Schema**: [https://anybody.com/api/schema/](https://anybody.com/api/schema/)

## Use Cases

### Sales Prospecting
Enrich LinkedIn Sales Navigator exports with verified emails for cold outreach.

### CRM Data Enrichment
Fill in missing contact data in your CRM with verified emails and phone numbers.

### Recruiting
Source candidates with direct contact information to bypass LinkedIn InMail limits.

### Marketing
Build targeted email lists with verified addresses to improve deliverability.

## Support

- **Documentation**: [https://anybody.com/api/docs/](https://anybody.com/api/docs/)
- **Support**: support@anybody.com
- **Website**: [https://anybody.com](https://anybody.com)

## License

MIT License - see [LICENSE](LICENSE) for details.

---

**Start enriching your B2B leads today at [Anybody.com](https://anybody.com)**
