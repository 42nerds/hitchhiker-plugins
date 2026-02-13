from setuptools import find_packages, setup

_version = "0.2.1"

setup(
    name="hitchhiker-plugin-ox",
    version=_version,
    python_requires=">=3.8",
    install_requires=[
        "hitchhiker",
        "ox-cloud-sdk",
        "click>=8,<9",
        "pyyaml>=6.0",
    ],
    entry_points={
        "hitchhiker.plugins": [
            "ox = hitchhiker_plugin_ox:get_commands",
        ]
    },
    packages=find_packages(),
)
