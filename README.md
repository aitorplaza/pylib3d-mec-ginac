
## Introduction

This package is an extension of the symbolical C++ library lib3d_mec_ginac for Python.

[lib3d_mec_ginac](http://www.imem.unavarra.es/3d_mec/download/lib3d-mec-ginac/eccomas2007_paper.pdf) provides all the features of a modern symbolic kernel (matrix algebra, expressions atomization, trigonometric simplifications, ...).
It is designed specifically to pose and solve equations in dynamical mechanical multibody systems.

pylib3d_mec_ginac brings all the features of this library to a high level interpreted language with a clean and easy to use API and a graphical user interface to visualize mechanical simulations.


## Installation

Tested on **Ubuntu 22.04 / 24.04 (64-bit)** with **Python 3.11+**, **NumPy 2.x**, **Cython 3.1+** and **VTK 9.5+** (earlier versions down to Python 3.7 may still work).

### System dependencies

Install the C++ build toolchain and libraries required by `lib_3d_mec_ginac`:

```bash
sudo apt-get update
sudo apt-get install -y g++ cmake pkg-config \
    libginac-dev libcln-dev libgsl-dev libblas-dev liblapack-dev libgl1-mesa-dev
```

Compile and install `lib_3d_mec_ginac` using CMake, then copy its headers and shared libraries into `include/` and `lib/linux/x86_64/` (see `update_libraries.sh` in the workspace repo for an automated workflow).

### Debugging

```bash
python setup.py --debug install
```

### Compiling and Installing

To compile and install only the core symbolic engine without GUI dependencies:

```bash
INSTALL_GUI=no pip install --no-build-isolation .
```

To compile and install the Python library with full GUI and 3D viewer support:

```bash
INSTALL_GUI=yes pip install --no-build-isolation ".[gui]"
```

To install test dependencies:

```bash
pip install ".[test]"
```

### Running tests

```bash
pytest tests/
```

## Usage

This software can be used in different ways.

#### As a python module

Import all the functions & classes of this library inside the python interpreter
and embed its features to your applications.

```bash
python
>>> from lib3d_mec_ginac import *
>>> ...
```

### As a framework (with 3D Viewer & IDE)

Use the integrated graphical user interface where you can build and simulate
mechanical systems within this library.
The interface includes an interactive console to run arbitrary python code
and a 3D viewer to display the mechanism.

Execute the next statement to start using it with the interactive IDE:
```bash
python -m lib3d_mec_ginac
```

To launch only the 3D viewer without the IDE editor/console:
```bash
python -m lib3d_mec_ginac --no-ide <path_to_example_or_script>
```

To run a script in non-graphical mode:
```bash
python -m lib3d_mec_ginac --no-gui <path_to_example_or_script>
```

![framework](docs/images/framework.png)


### Try it online

Finally you can run a jupyter notebook and use this library. No installation needed, but features are limited ( 3D viewer is not avaliable ).

[Try it now!](https://pylib3d-mec-ginac.herokuapp.com/notebooks/Untitled.ipynb)





## Documentation

Most of the classes and methods of the API are documented.
You can use the command ```help``` inside the Python interpreter to get information about them
e.g:
```python
from lib3d_mec_ginac import System
help(System)
```

Also [this page](https://pylib3d-mec-ginac-docs.herokuapp.com/) contains the reference of the API and a quick start tutorial.





## Examples


This library provides a few usage examples under the directory [examples/](examples/)
Here we list a few of them

#### Four bar linkage

![four-bar](docs/images/four-bar.gif)

Go to the directory where you downloaded this
repository and run this example with:
```
python -m lib3d_mec_ginac examples/four_bar
```


#### Simple pendulum

![simple-pendulum](docs/images/simple-pendulum.gif)

Go to the directory where you downloaded this repository and run this example with:
```
python -m lib3d_mec_ginac examples/simple_pendulum
```



## License

This project is under [GPLv2 license](LICENSE.txt)
