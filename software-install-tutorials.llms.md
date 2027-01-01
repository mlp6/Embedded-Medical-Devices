# Software Installation and Tutorials

BME554L (Fall 2026)

Published

September 17, 2026

## Git (Version Control)

Please follow the instructions on this dedicated [git page](resources/git.llms.md) to:

- Install `git`

- Configure `git`

- Setup an SSH key

- Provide links to `git` tutorials to remind you how to use `git` version control

## Visual Studio Code (IDE)

We will be using [Visual Studio Code](https://code.visualstudio.com/) as the IDE for all projects in this class. In addition to installing the base program, please install the following Extensions:

- `nRF Connect for VS Code (Extension Pack)`

- `GitLens` (help with `git` operations / visualization)

- `C/C++`

- `Cmake`

> **WARNING:**
>
> Do not install the `cmake` extension pack because it includes `CMake Tools` that has some incompatibilities with the Zephyr build tools.

- [GitHub CoPilot Chat](https://code.visualstudio.com/docs/copilot/overview) AI coding assistant (optional, but highly recommended for inline autocompletion)

> **TIP:**
>
> You can get “Pro” status for GitHub CoPilot by signing up for a free [GitHub Education Student](https://github.com/education/students) account.\
> You will need a document to verify your student status that includes your dates of enrollment, which your DukeCard does not contain. Instead, you can get an Enrollment Verification document through DukeHub (Academics Tab) and convert the downloaded PDF to a JPG or PNG file to upload to GitHub.

- `Codex` for explaining code and drafting small snippets, as allowed by the [AI policy](course-syllabus.llms.md#can-i-use-ai) (you can enroll in ChatGPT EDU through Duke’s [Software Manager](https://software-manager.oit.duke.edu/))

## State Diagram Software

We will be generating state diagrams all semester, which can be done with a variety of different software packages, described [here](resources/state_diagram.llms.md). Please be sure to have one of the described software packages ready for you to prepare state diagrams this semester.

## Zephyr SDK / nRF Connect / Nordic Dev Academy

- Sign up for an account on the [Nordic Semiconductor DevAcademy](https://academy.nordicsemi.com/courses/nrf-connect-sdk-fundamentals/)

- Please complete the following tutorial to get your environment setup for using the Nordic nRF Connect SDK: [Lesson 1 - nRF Connect SDK Introduction](https://academy.nordicsemi.com/lessons/lesson-1-nrf-connect-sdk-introduction/)

This will run you through the process of:

- Installing the [nRF Connect for VS Code](https://nrfconnect.github.io/vscode-nrf-connect/index.html) extension pack.

- Installing all of the associated `nRF Connect` tools for your laptop, including the `nRF Connect SDK` and associated `toolchain`.

> **TIP:**
>
> Be sure to use the `nRF Connect SDK v3.4.0 (LTS)` for this class. The code snippets provided throughout the semester will be based on this version of the SDK.

- Once you have the hardware you need to order described below, flash the `zephyr/samples/basic/blinky` to your `nRF52833DK`.

> **TIP:**
>
> Make sure you can successfully do this, as it will test your USB cable connection, USB serial port device permissions and your build/flash environment.

> **IMPORTANT:**
>
> You will be doing all of the lessons in this Nordic Dev Academy fundamentals course and earning the online certification by the end of the semester will count towards your final grade.

## Hardware to Buy

- Order a [nRF52833DK](https://www.nordicsemi.com/Products/Development-hardware/nrf52833-dk).

- If you want to 3D print an enclosure for your nRF52833DK, you can find a design here: [3D Printable Enclosure for nRF52833 DK](https://github.com/mlp6/nRF-DK-enclosure).

- Make sure you have the appropriate USB cable to flash the device from your laptop. This may require an adaptor for some laptops.

> **IMPORTANT:**
>
> Make sure that your USB cable supports data transfer and is not just a charging cable.

> **WARNING:**
>
> We will not have USB cables, memory keys and adapters available in the lab.

- You will also need a USB memory key to transfer data from the lab oscillopscopes to your laptop. These oscilloscopes use a USB-A port, so if your laptop only has USB-C ports, you will need an adaptor.

- Order a [MCP9808 High Accuracy I2C Temperature Sensor Breakout Board](https://www.adafruit.com/product/1782). (Link is to Adafruit, but you can get it from other vendors as well.)

## Technical Reports: Jupyter Notebooks

Lab exercises will require data analysis to be performed in Jupyter notebooks. Please review the [Technical Report Preparation](resources/technical_report.llms.md) page to make sure that you have all of the necessary tools to edit Jupyter notebooks and access to the necessary Python packages.

## What to Submit

Complete the online Gradescope “quiz” indicating completion of each of the main tasks above.
