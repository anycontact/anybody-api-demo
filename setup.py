from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="anybody-api",
    version="1.0.0",
    author="Anybody.com",
    author_email="support@anybody.com",
    description="Python client for Anybody.com B2B Lead Discovery API - Find verified emails and phone numbers",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/anybody-com/anybody-api-python",
    project_urls={
        "Documentation": "https://anybody.com/api/docs/",
        "Homepage": "https://anybody.com",
        "Bug Tracker": "https://github.com/anybody-com/anybody-api-python/issues",
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Communications :: Email",
        "Topic :: Office/Business",
    ],
    keywords=[
        "email verification",
        "lead generation",
        "b2b leads",
        "sales intelligence",
        "contact database",
        "email finder",
        "phone finder",
        "linkedin enrichment",
        "cold email",
        "outbound sales",
        "anybody",
        "anybody.com"
    ],
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.28.0",
    ],
    py_modules=["anybody_client"],
)
