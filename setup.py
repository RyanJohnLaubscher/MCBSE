"""
Legacy setup.py — kept for compatibility with older tooling. Authoritative
metadata lives in pyproject.toml; keep them aligned if you edit either.
"""

from setuptools import setup, find_packages

with open('README.md', 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='mcbse',
    version='0.1.0',
    author='Ryan John Laubscher',
    author_email='ryanmusic@mac.com',
    description=(
        'MCBSE reference implementation (research scaffold) — Python sketch '
        'of the channel-hierarchy architecture in UK Patent Application 2604079.0.'
    ),
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/RyanJohnLaubscher/MCBSE',
    packages=find_packages(exclude=['tests*', 'examples*', 'archive*']),
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Science/Research',
        'Intended Audience :: Developers',
        'Topic :: Scientific/Engineering :: Artificial Intelligence',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
    ],
    python_requires='>=3.9',
    install_requires=[
        'numpy>=1.21.0',
        'opencv-python>=4.5.0',
    ],
    extras_require={
        'dev': [
            'pytest>=7.0',
            'pytest-cov>=4.0',
            'black>=22.0',
            'flake8>=5.0',
        ],
        'viz': [
            'matplotlib>=3.5.0',
            'networkx>=2.8.0',
        ],
        'server': [
            'fastapi>=0.95.0',
            'uvicorn>=0.21.0',
            'pydantic>=2.0.0',
        ],
    },
    entry_points={
        'console_scripts': [
            'mcbse=mcbse.cli:main',
            # mcbse-server requires the [server] extra
            'mcbse-server=mcbse.server:main',
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
