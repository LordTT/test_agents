from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="openhands-sdk",
    version="0.1.0",
    author="OpenHands Team",
    author_email="openhands@all-hands.dev",
    description="OpenHands SDK for building AI agents",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/all-hands/openhands",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.8',
    install_requires=[
        "typing_extensions>=4.0.0",
        "pydantic>=2.0.0",
    ],
)