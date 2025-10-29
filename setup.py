from setuptools import setup, find_packages

setup(
    name="cs",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "boto3",
        "prowler",
        "ScoutSuite",
        "cloudsplaining",
        "checkov"
    ],
    entry_points={
        "console_scripts": [
            "cs = cs_cli:main"
        ]
    },
)
