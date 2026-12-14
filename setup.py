from setuptools import setup, find_packages
classifiers = [
    "Development Status :: 5 - Production/Stable",
    "Operating System :: Microsoft :: Windows :: Windows 11",
    "Operating System :: Android",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Intended Audience :: Developers",
    "Topic :: Database"
]
with open("README.md") as description:
    message = description.read()


setup(
    name="sitsoDB",
    version="0.0.4",
    description="A Data Managament Library for Simple Terminal Projects",
    long_description=message,
    long_description_content_type="text/markdown",
    url="https://github.com/oxsitso7/sitsoDB.git",
    author="Manasseh Kpormegbe",
    author_email="manassekpormegbe@gmail.com",
    license="MIT",
    project_urls={
      "Docs and Source": "https://github.com/oxsitso7/sitsoDB.git" 
    },
    classifiers=classifiers,
    keywords="database",
    packages=find_packages(),
    install_requires=["pandas","twine"],
    package_data={
        'sitsoDB':['seriesDB.csv', 'shelfDB.csv', 'standardDB.csv']
    },
    include_package_data=True,
    python_requires=">3.0"
)