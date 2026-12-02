from pathlib import Path

from setuptools import find_packages, setup

HERE = Path(__file__).parent

setup(
    name="hhru_parser",
    version="0.1.0",
    description="Парсер вакансий hh.ru: сбор, кэширование, аналитика",
    long_description=(HERE / "README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    python_requires=">=3.11",
    packages=find_packages(exclude=("tests", "tests.*")),
    install_requires=[
        "requests>=2.31",
        "beautifulsoup4>=4.12",
        "lxml>=5",
        "tqdm>=4.66",
        "matplotlib>=3.8",
    ],
    extras_require={
        "dev": ["pytest>=8", "ruff>=0.4"],
        "async": ["aiohttp>=3.9"],
        "api": ["fastapi>=0.110", "uvicorn[standard]>=0.29"],
    },
    entry_points={
        "console_scripts": [
            "hhru-parser = hhru_parser.src.cli:main",
        ],
    },
)
