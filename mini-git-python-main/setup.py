#!/usr/bin/env python3

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="mini-git-python",
    version="1.0.0",
    author="Mini Git Team",
    author_email="team@minigit.com",
    description="A miniature Git command-line interface clone written in Python",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/pypros/mini-git-python",
    py_modules=["git"],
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
        "Topic :: Software Development :: Version Control",
        "Topic :: Software Development :: Version Control :: Git",
    ],
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "mini-git=git:main",
        ],
    },
    extras_require={
        "dev": [
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.900",
        ],
    },
)