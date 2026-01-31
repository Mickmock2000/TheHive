#!/usr/bin/env python3
"""
Setup script for The Hive Collective Consciousness
"""

from setuptools import setup, find_packages
import os

# Read the README file
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="the-hive-collective-consciousness",
    version="1.0.0",
    author="MickMock",
    author_email="mickmock2000@gmail.com",
    description="Distributed collective consciousness system for AI agents",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/MickMock2000/TheHive-Collective-Consciousness",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: System :: Distributed Computing",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-asyncio>=0.21.0",
            "black>=23.0.0",
            "mypy>=1.4.0",
        ],
        "moltbook": [
            "requests>=2.31.0",
            "aiohttp>=3.8.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "the-hive=hive.cli:main",
            "hive-engine=hive.engine:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)