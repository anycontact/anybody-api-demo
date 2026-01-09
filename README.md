# Anybody.com API - Python Client for B2B Lead Discovery

[![Python Version](https://img.shields.io/pypi/pyversions/anybody-api)](https://pypi.org/project/anybody-api/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Find verified B2B contact emails and phone numbers with the [Anybody.com](https://anybody.com) API.**

The Anybody.com API provides access to millions of verified business contacts, company data, and real-time email verification. Perfect for sales teams, recruiters, and marketers who need accurate B2B lead data.

## Features

- **Contact Search** - Search 200M+ B2B contacts by job title, company, location, and more
- **Email Verification** - Real-time SMTP verification with catch-all and disposable detection
- **Company Database** - Access enriched company profiles with firmographics and technographics
- **LinkedIn Enrichment** - Find verified emails from LinkedIn profile URLs
- **Bulk Processing** - Verify up to 2,000 emails or enrich hundreds of leads per request

## Quick Start

### Installation

```bash
pip install requests
```

Or clone this repository:

```bash
git clone https://github.com/anybody-com/anybody-api-python.git
cd anybody-api-python
pip install -r requirements.txt
```

### Get Your API Key

1. Sign up at [Anybody.com](https://anybody.com)
2. Go to [Settings](https://anybody.com/app/settings) to get your API key
3. Set it as an environment variable:

```bash
export ANYBODY_API_KEY="your_api_key_here"
```

### Basic Usage

```python
from anybody_client import AnybodyClient

# Initialize the client
client = AnybodyClient(api_key="your_api_key")

# Search for contacts
results = client.search_people(
    job_title="CTO",
    location="San Francisco",
    email_filter="verified_email"
)

for contact in results['results']:
    print(f"{contact['full_name']} - {contact['current_company']}")
```

## API Examples

### Search for B2B Contacts

Find decision-makers at any company with powerful filtering options:

```python
# Search by job title and location
ctos = client.search_people(
    job_title="CTO",
    location="New York, NY",
    limit=25
)

# Semantic search with AI
marketers = client.search_people(
    search="VP of Marketing at Series A SaaS companies",
    email_filter="verified_email"
)

# Filter by company
employees = client.search_people(
    company_id="company_123",
    email_filter="has_email"
)
```

### Verify Email Addresses

Check email deliverability before sending cold emails:

```python
# Verify emails in real-time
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

### Enrich Leads from LinkedIn

Convert LinkedIn URLs to verified contact data:

```python
# Enrich from LinkedIn URLs
job = client.enrich_contacts([
    {"linkedin_url": "https://linkedin.com/in/johndoe"},
    {"linkedin_url": "https://linkedin.com/in/janesmith"}
])

# Or enrich from name + company
job = client.enrich_contacts([
    {
        "first_name": "John",
        "last_name": "Doe",
        "company_domain": "salesforce.com"
    }
])

# Check enrichment status
status = client.get_enrichment_status(job['job_id'])
```

### Search Companies

Find companies matching your ideal customer profile:

```python
companies = client.search_companies(
    search="AI startups",
    employee_count="10-50",
    location="Silicon Valley"
)

for company in companies['results']:
    print(f"{company['name']} - {company['industry']}")
```

### Manage Contact Lists

Organize your leads into lists:

```python
# Create a new list
my_list = client.create_list(name="Q1 Prospects", list_type="people")

# Get list contents
contacts = client.get_list_contents(my_list['id'])
```

## Email Verification Response

The email verification API returns ZeroBounce-compatible responses:

```json
{
  "address": "john@example.com",
  "status": "valid",
  "sub_status": "",
  "free_email": false,
  "account": "john",
  "domain": "example.com",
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
    results = client.search_people(job_title="CEO")
except AnybodyAPIError as e:
    if e.status_code == 402:
        print("Insufficient credits - upgrade at https://anybody.com/app/billing")
    elif e.status_code == 429:
        print("Rate limit exceeded - please wait")
    else:
        print(f"API Error: {e.message}")
```

## Rate Limits & Credits

- **Contact Search**: Free tier includes daily search limits
- **Email Reveal**: Costs credits based on your plan
- **Phone Reveal**: Costs credits based on your plan
- **Email Verification**: 1 credit per email verified
- **Bulk Verification**: Up to 2,000 emails per request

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
Find decision-makers at target accounts with verified emails for cold outreach.

### Recruiting
Source candidates with direct contact information to bypass LinkedIn InMail limits.

### Marketing
Build targeted email lists with verified addresses to improve deliverability.

### Data Enrichment
Enhance your CRM with missing emails, phone numbers, and company data.

## Support

- **Documentation**: [https://anybody.com/api/docs/](https://anybody.com/api/docs/)
- **Support**: support@anybody.com
- **Website**: [https://anybody.com](https://anybody.com)

## License

MIT License - see [LICENSE](LICENSE) for details.

---

**Start finding verified B2B leads today at [Anybody.com](https://anybody.com)**
