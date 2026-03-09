from setuptools import setup, find_packages
import os

# Read the contents of README.md
this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, "README.md"), encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="legaldatasets",
    version="0.1.0",
    author="Renzo Caceres Rossi",
    author_email="arenzocaceresrossi@gmail.com",
    description=(
    "A curated collection of legal, criminal justice, and political datasets for "
    "data analysis, statistical modeling, and machine learning research. "
    "Includes U.S. crime rates, court decisions, asylum and immigration data, "
    "election results, lawsuits, incarceration statistics, insurance claims, "
    "foreign aid, corruption investigations, domestic violence, jury behavior, "
    "and more from curated R packages on CRAN."
    ),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/lightbluetitan/legaldatasets-py",
    project_urls={
        "Bug Tracker": "https://github.com/lightbluetitan/legaldatasets-py/issues",
        "Documentation": "https://github.com/lightbluetitan/legaldatasets-py",
        "Source Code": "https://github.com/lightbluetitan/legaldatasets-py",
    },
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "legaldatasets": [
            "data/*.csv",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
    
    # Audience
    "Intended Audience :: Developers",
    "Intended Audience :: Education",
    "Intended Audience :: Science/Research",
    
    # License
    "License :: OSI Approved :: GNU General Public License v3 (GPLv3)",
    
    # Topics
    "Topic :: Scientific/Engineering :: Artificial Intelligence",
    "Topic :: Scientific/Engineering :: Information Analysis",
    "Topic :: Software Development :: Libraries :: Python Modules",
    
    # Python Versions
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.8",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    
    # OS
    "Operating System :: OS Independent",
    
    # Language
    "Natural Language :: English",

    ],
    keywords=(
    "law, crime, justice, datasets, elections, incarceration, immigration, "
    "asylum, lawsuits, corruption, domestic violence, drug offenses, "
    "death penalty, jury, insurance claims, bankruptcy, foreign aid, "
    "criminal justice, political data, voting, sentencing, police, "
    "data science, statistics, research, criminology, political science"
    ),
    python_requires=">=3.8",
    install_requires=[
        "pandas>=1.5",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov",
            "black",
            "flake8",
            "mypy",
        ],
        "docs": [
            "mkdocs",
            "mkdocs-material",
        ],
    },
    license="GPL-3.0",
    zip_safe=False,
)