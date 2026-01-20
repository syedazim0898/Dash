from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="dash-tiptap-mention",
    version="1.0.0",
    author="Developer",
    description="A Dash component for Tiptap rich text editor with @mention functionality",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/dash-tiptap-mention",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Framework :: Dash",
    ],
    python_requires=">=3.8",
    install_requires=[
        "dash>=2.0.0",
    ],
    include_package_data=True,
    package_data={
        'dash_tiptap_mention': ['build/*'],
    }
)
