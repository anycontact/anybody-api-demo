"""
Anybody.com API Python Client

A lightweight Python client for the Anybody.com Lead Discovery API.
Find verified B2B contacts, company data, and email verification.

Documentation: https://anybody.com/api/docs/
Get your API key: https://anybody.com/app/settings
"""

import requests
from typing import Optional, List, Dict, Any
from dataclasses import dataclass
from enum import Enum


class EmailStatus(Enum):
    """Email verification status codes"""
    VALID = "valid"
    INVALID = "invalid"
    CATCH_ALL = "catch-all"
    UNKNOWN = "unknown"


@dataclass
class VerificationResult:
    """Email verification result from Anybody.com"""
    address: str
    status: str
    sub_status: str
    free_email: bool
    account: str
    domain: str
    mx_record: Optional[str]
    mx_found: bool
    smtp_provider: Optional[str]
    is_catch_all: bool
    processed_at: str


class AnybodyAPIError(Exception):
    """Exception raised for Anybody.com API errors"""
    def __init__(self, message: str, status_code: int = None, details: dict = None):
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class AnybodyClient:
    """
    Python client for Anybody.com Lead Discovery API.

    Anybody.com is a B2B lead discovery platform that provides:
    - Contact search with verified emails and phone numbers
    - Company database with enriched firmographic data
    - Real-time email verification
    - Bulk enrichment from LinkedIn URLs

    Example:
        >>> client = AnybodyClient(api_key="your_api_key")
        >>> contacts = client.search_people(job_title="CEO", location="San Francisco")
        >>> for contact in contacts['results']:
        ...     print(f"{contact['full_name']} - {contact['current_company']}")
    """

    BASE_URL = "https://anybody.com/api"

    def __init__(self, api_key: str, base_url: str = None):
        """
        Initialize the Anybody.com API client.

        Args:
            api_key: Your Anybody.com API key (get it at https://anybody.com/app/settings)
            base_url: Optional custom API base URL
        """
        self.api_key = api_key
        self.base_url = base_url or self.BASE_URL
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Token {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def _request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Make an authenticated request to the API"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.request(method, url, **kwargs)

        if response.status_code == 402:
            raise AnybodyAPIError(
                "Insufficient credits. Please upgrade your plan at https://anybody.com/app/billing",
                status_code=402
            )
        elif response.status_code == 429:
            raise AnybodyAPIError(
                "Rate limit exceeded. Please wait before making more requests.",
                status_code=429
            )
        elif response.status_code >= 400:
            error_data = response.json() if response.text else {}
            raise AnybodyAPIError(
                error_data.get("error", f"API error: {response.status_code}"),
                status_code=response.status_code,
                details=error_data
            )

        return response.json()

    # ==================== Contact Search ====================

    def search_people(
        self,
        search: str = None,
        job_title: str = None,
        company_id: str = None,
        location: str = None,
        email_filter: str = None,
        phone_filter: str = None,
        limit: int = 25,
        offset: int = 0
    ) -> Dict[str, Any]:
        """
        Search for B2B contacts with verified email addresses.

        Find decision-makers, executives, and professionals across millions
        of verified business contacts.

        Args:
            search: Semantic search query (e.g., "marketing directors at tech startups")
            job_title: Filter by job title (e.g., "CEO", "VP Sales")
            company_id: Filter by specific company ID
            location: Filter by location (e.g., "San Francisco, CA")
            email_filter: Filter contacts with emails ("has_email", "verified_email")
            phone_filter: Filter contacts with phones ("has_phone", "verified_phone")
            limit: Number of results per page (max 100)
            offset: Pagination offset

        Returns:
            Dictionary with 'count', 'results', 'next', 'previous'

        Example:
            >>> results = client.search_people(
            ...     job_title="CTO",
            ...     location="New York",
            ...     email_filter="verified_email"
            ... )
            >>> print(f"Found {results['count']} CTOs in New York")
        """
        params = {
            "limit": min(limit, 100),
            "offset": offset
        }

        data = {}
        if search:
            data["search"] = search
        if job_title:
            data["job_title"] = job_title
        if company_id:
            data["current_company_new__id"] = company_id
        if location:
            data["location"] = location
        if email_filter:
            data["email_filter"] = email_filter
        if phone_filter:
            data["phone_filter"] = phone_filter

        return self._request("POST", "/people/", params=params, json=data)

    def get_person(self, person_id: str) -> Dict[str, Any]:
        """
        Get detailed information about a specific contact.

        Reveals verified email addresses and phone numbers (costs credits).

        Args:
            person_id: The unique contact ID

        Returns:
            Complete contact profile with emails and phone numbers
        """
        return self._request("GET", f"/people/{person_id}/")

    def export_person(self, person_id: str, format: str = "json") -> Dict[str, Any]:
        """
        Export a contact's data in CSV or JSON format.

        Args:
            person_id: The unique contact ID
            format: Export format ("csv" or "json")

        Returns:
            Contact data in requested format
        """
        return self._request("GET", f"/people/{person_id}/export/", params={"format": format})

    # ==================== Company Search ====================

    def search_companies(
        self,
        search: str = None,
        keyword_search: str = None,
        industries: List[str] = None,
        employee_count: str = None,
        location: str = None,
        limit: int = 25,
        offset: int = 0
    ) -> Dict[str, Any]:
        """
        Search for companies with enriched firmographic data.

        Access company profiles with employee counts, industries,
        technologies, and contact information.

        Args:
            search: Semantic company search query
            keyword_search: Keyword-based company search
            industries: List of industry filters
            employee_count: Employee count range (e.g., "50-200")
            location: Company headquarters location
            limit: Number of results per page (max 100)
            offset: Pagination offset

        Returns:
            Dictionary with 'count', 'results', 'next', 'previous'

        Example:
            >>> companies = client.search_companies(
            ...     search="AI startups",
            ...     employee_count="10-50",
            ...     location="Silicon Valley"
            ... )
        """
        params = {
            "limit": min(limit, 100),
            "offset": offset
        }

        data = {}
        if search:
            data["search"] = search
        if keyword_search:
            data["keyword_search"] = keyword_search
        if industries:
            data["industries"] = industries
        if employee_count:
            data["employee_count"] = employee_count
        if location:
            data["location"] = location

        return self._request("POST", "/companies/", params=params, json=data)

    def get_company(self, company_id: str) -> Dict[str, Any]:
        """
        Get detailed company information.

        Args:
            company_id: The unique company ID

        Returns:
            Complete company profile with employees and contact info
        """
        return self._request("GET", f"/companies/{company_id}/")

    # ==================== Email Verification ====================

    def verify_emails(self, emails: List[str]) -> Dict[str, Any]:
        """
        Verify email addresses in real-time.

        Check email deliverability with SMTP verification, catch-all detection,
        and disposable email filtering.

        Args:
            emails: List of email addresses to verify (max 200)

        Returns:
            Dictionary with verification results and credits used

        Example:
            >>> result = client.verify_emails(["john@example.com", "jane@company.com"])
            >>> for email_result in result['results']:
            ...     print(f"{email_result['address']}: {email_result['status']}")
        """
        if len(emails) > 200:
            raise AnybodyAPIError("Maximum 200 emails per request. Use bulk_verify_emails for larger batches.")

        return self._request("POST", "/verify-emails/", json={"emails": emails})

    def bulk_verify_emails(self, emails: List[str]) -> Dict[str, Any]:
        """
        Submit a bulk email verification job.

        For verifying large email lists (up to 2,000 per request).
        Returns a task_id to check progress.

        Args:
            emails: List of email addresses to verify (max 2,000)

        Returns:
            Dictionary with task_id and initial status
        """
        if len(emails) > 2000:
            raise AnybodyAPIError("Maximum 2,000 emails per bulk request.")

        return self._request("POST", "/verify-emails/bulk/", json={"emails": emails})

    def get_bulk_verification_status(self, task_id: str) -> Dict[str, Any]:
        """
        Check the status of a bulk email verification job.

        Args:
            task_id: The task ID from bulk_verify_emails

        Returns:
            Job status, progress, and results when complete
        """
        return self._request("GET", f"/verify-emails/bulk/{task_id}/")

    # ==================== Enrichment ====================

    def enrich_contacts(self, contacts: List[Dict[str, str]], name: str = None) -> Dict[str, Any]:
        """
        Enrich contacts from LinkedIn URLs or name+company.

        Find verified emails and phone numbers for your leads.

        Args:
            contacts: List of contact data, each with either:
                      - {"linkedin_url": "https://linkedin.com/in/..."}
                      - {"first_name": "John", "last_name": "Doe", "company_domain": "example.com"}
            name: Optional name for the enrichment job

        Returns:
            Enrichment job with id, name, status, total, list_id, created_at

        Example:
            >>> job = client.enrich_contacts([
            ...     {"linkedin_url": "https://linkedin.com/in/johndoe"},
            ...     {"first_name": "Jane", "last_name": "Smith", "company_domain": "acme.com"}
            ... ])
            >>> status = client.get_enrichment_status(job['id'])
        """
        payload = {"rows": contacts}
        if name:
            payload["name"] = name
        return self._request("POST", "/enrichment/jobs/", json=payload)

    def get_enrichment_status(self, job_id: int) -> Dict[str, Any]:
        """
        Check enrichment job status and retrieve results.

        Args:
            job_id: The job ID from enrich_contacts (integer)

        Returns:
            Job status with: id, name, status, total, processed, matched,
            not_found, failed, error_message, list_id, created_at,
            started_at, completed_at
        """
        return self._request("GET", f"/enrichment/jobs/{job_id}/")

    # ==================== Lists ====================

    def get_lists(self) -> Dict[str, Any]:
        """Get all contact and company lists"""
        return self._request("GET", "/lists/")

    def create_list(self, name: str, list_type: str = "people") -> Dict[str, Any]:
        """
        Create a new contact or company list.

        Args:
            name: Name for the new list
            list_type: "people" or "company"

        Returns:
            Created list object
        """
        return self._request("POST", "/lists/", json={"name": name, "type": list_type})

    def get_list_contents(self, list_id: str, limit: int = 25, offset: int = 0) -> Dict[str, Any]:
        """
        Get contents of a specific list.

        Args:
            list_id: The list ID
            limit: Number of results per page
            offset: Pagination offset

        Returns:
            Paginated list of contacts or companies
        """
        return self._request("GET", f"/lists/{list_id}/contents/", params={"limit": limit, "offset": offset})

    # ==================== Saved Searches ====================

    def get_saved_searches(self) -> Dict[str, Any]:
        """Get all saved searches"""
        return self._request("GET", "/saved-searches/")

    def create_saved_search(self, name: str, filters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Save a search for quick access.

        Args:
            name: Name for the saved search
            filters: Search filter configuration

        Returns:
            Created saved search object
        """
        return self._request("POST", "/saved-searches/", json={"name": name, "filters": filters})

    # ==================== User & Credits ====================

    def get_current_user(self) -> Dict[str, Any]:
        """
        Get current user profile and credit balance.

        Returns:
            User profile with subscription and credits info
        """
        return self._request("GET", "/current-user/")

    def get_plans(self) -> List[Dict[str, Any]]:
        """
        Get available subscription plans.

        Returns:
            List of available plans with pricing and features
        """
        return self._request("GET", "/plans/")
