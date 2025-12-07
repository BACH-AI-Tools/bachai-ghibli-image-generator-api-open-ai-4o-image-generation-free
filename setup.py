#!/usr/bin/env python3
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="bach-ghibli_image_generator_api_open_ai_4o_image_generation_free",
    version="1.0.0",
    description="MCP server for accessing Ghibli Image Generator Api Open Ai 4O Image Generation Free API",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="bachstudio",
    python_requires=">=3.10",
    install_requires=[
        "fastmcp>=2.0.0",
        "httpx>=0.25.0",
    ],
    py_modules=["server"],
    entry_points={
        "console_scripts": [
            "bach_ghibli_image_generator_api_open_ai_4o_image_generation_free=server:main",
        ],
    },
    package_data={
        "": ["openapi.json"],
    },
    include_package_data=True,
)
