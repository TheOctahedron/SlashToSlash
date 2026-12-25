# SlashToSlash



# Purpose

SlashToSlash - **a small utility that allows you to replace backslashes with forward slashes. For Windows.**

![slashtoslash](assets/screenshots/slashtoslash.png)




## Requirements
- Python 3.10+
- No external runtime dependencies.




## Installation

**Default**
```Bash
pip install .
```

**Development**
```Bash
pip install -e .
```




## Usage
After installing SlashToSlash, you can launch it from any terminal using:

```Bash
slashto
```

or

```Bash
slashtoslash
```

No need to manually execute main.py.
Example:
```Bash
> slashto
-- SlashToSlash --
Enter the Path 
> C:\Users\octahedron\Music  

C:/Users/octahedron/Music
```




## Architecture
```Bash
SlashToSlash/
├── .gitignore                                                   ← Git exclusion rules
├── assets/                                                      ← Project graphic data
│   ├── images/                                                  ← Directory with various graphic data
│   └── screenshots/                                             ← Directory for storing screenshots
├── LICENSE                                                      ← Project license
├── pyproject.toml                                               ← Project metadata and dependencies
├── README.md                                                    ← Project overview and documentation
└── src/                                                         ← Src layout
    └── slashtoslash/                                            ← Main directory
        ├── __init__.py                                          ← Main package initialization
        ├── core/                                                ← Project logic
        │   ├── __init__.py                                      ← Core package initialization
        │   └── replace_backslashes_with_forward_slashes.py      ← Path separator file
        └── main.py                                              ← Application entry point
```




Copyright © 2026 [TheOctahedron](https://github.com/TheOctahedron)