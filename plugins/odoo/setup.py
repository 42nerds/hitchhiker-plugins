from setuptools import find_packages, setup

_version = "0.1.0"

setup(
    name="hitchhiker-plugin-odoo",
    version=_version,
    description="Odoo plugin for hitchhiker CLI",
    python_requires=">=3.8",
    install_requires=[
        "hitchhiker",
        "click>=8,<9",
        "jinja2",
    ],
    extras_require={
        "odoo": [
            "click-odoo>=1.6,<2",
        ],
        "odoo-dev": [
            "click-odoo>=1.6,<2",
            "pyyaml>=6.0.1,<7",
            "PyGithub>=2.1.1,<3",
        ],
        "copier": [
            "copier>=8.0.0,<10",
        ],
    },
    entry_points={
        "hitchhiker.plugins": [
            "odoo = hitchhiker_plugin_odoo:get_commands",
        ]
    },
    packages=find_packages(),
    package_data={
        "hitchhiker_plugin_odoo": ["data/templates/*.j2"],
    },
    include_package_data=True,
)
