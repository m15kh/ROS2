## Building the Workspace

To build your ROS 2 workspace with symbolic links (useful for development), run:

```sh
colcon build --symlink-install
```

This command builds all packages in the workspace and creates symbolic links to the source files, allowing you to see changes without rebuilding.

## Creating a New C++ Package

To create a new C++ package named `my_cpp_pkg` with `ament_cmake` as the build type and `first_package` as a dependency, use:

```sh
ros2 pkg create first_package --build-type ament_cmake 
```

This command sets up the package structure and adds the specified dependency.

## Creating a New Python Package

To create a new Python package named `my_python_pkg` with `ament_python` as the build type and `first_package` as a dependency, use:

```sh
```

This command creates the package structure for a Python-based ROS 2 package and adds the specified dependency.