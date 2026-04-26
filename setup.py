from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="LLMOPS-3",
    version="0.1",
    author="kartikaygautam",
    packages=find_packages(),
    install_requires = requirements,
)