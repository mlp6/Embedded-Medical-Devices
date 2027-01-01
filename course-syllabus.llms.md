# Embedded Medical Devices

BME554L (Fall 2026)

## Personnel

### Instructor

Dr. Mark Palmeri (`mlp6`)

- [Teams](https://teams.microsoft.com) (fastest response time)

- [Email](mailto:mark.palmeri@duke.edu) (24-48 hour response time)

- [Office Hours](https://calendly.com/mark-palmeri)

### Teaching Assistants

- [Emily Song](mailto:emily.c.song@duke.edu)

- [Jack Rinaldi](mailto:jack.rinaldi@duke.edu)

- [Kaden Bock](mailto:kaden.bock@duke.edu)

- [Kerry Eller](mailto:kerry.eller@duke.edu)

TA office hours (in the lab), will be posted on the Canvas calendar.

> **TIP:**
>
> Any questions related to code, data analysis, etc. should be asked as GitLab Issues assigned to a TA and Dr. Palmeri.

## Course Times & Locations

### Lecture

Monday & Wednesday, 08:30-09:45, Wilkinson 132 (Panopto recorded)

### Lab

Location: CIEMAS B209 (Door Code: 2-5-1)

There are no formally scheduled lab sections, but you will need to use the lab equipment to perform testing of your devices. Some lectures will be held in the lab to allow you to test your hardware. Your TAs will announce times when they will hold additional lab hours.

The lab is available whenever classes are not scheduled in the space ([lab calendar](https://duke.is/b209-calendar)).

> **IMPORTANT:**
>
> Please review the [lab policies](bme-lab-policies.llms.md) before using the lab for the first time this semester.

> **WARNING:**
>
> No food or drink is allowed in the lab! Failure to adhere to this policy will have consequences on your course participation grades.

## Course Objectives

This course will give students experience with the design, function and deployment of embedded medical devices. Students will have hands on experience with electronic hardware and firmware (software) development, along with gaining experience with biosignal transduction into circuits.

Upon completion of this course, students should be able to:

- Version control software / firmware development using `git`.

- Use an Integrated Development Environment (IDE) for firmware development.

- Describe hardware using a Devicetree hierarchical data structure.

- Develop firmware using Zephyr as a bare-metal super-loop and a Realtime Operating System (RTOS)

- Implement state machines and generate state diagrams using the Unified Modeling Language (UML).

- Utilize callbacks / interrupt service routines for realtime event detection and response.

- Utilize threads and work queues.

- Develop firmware to control common peripherals, including GPIO, ADC and PWM.

- Use different serial communication protocols, including UART, I2C, SPI, and BLE.

- Utilize firmware logging at different levels.

- Test firmware implementation on the `nRF52833DK` using electronic bench equipment and generate technical reports with data analysis for device verification.

- Develop firmware with workflows that adhere to relevant industry and safety standards (e.g., UL, IEC60601, IEC62304) for FDA 510k clearance.

## Prerequisites

### Mandatory

- EGR105L or equivalent experience \[git, Python\]
- Instrumentation (BME354L) / Mechatronics
- Signals & Systems (BME271/671 or equivalent experience \[filtering, FFTs\])

## Learning Management System

We will be using [Canvas](https://canvas.duke.edu) as the learning management system for this course. Most resources will be linked to the course website. All grades will be posted via Canvas/Gradescope.

Duke’s [GitLab](https://gitlab.oit.duke.edu) server will be used for most course lab exercises, and code-related questions will be submitted to Dr. Palmeri / TAs using GitLab Issues.

## Class Schedule

This class is organized in a sequence of modules. Specific details surrounding dates for assignments associated with each module will be posted to Canvas/Gradescope and linked below.

This course uses a version of [Mastery Learning](https://en.wikipedia.org/wiki/Mastery_learning), where “mastery” of a given module is necessary to progress onto the subsequent module. Quizzes are used to evaluate “knowledge”; lab exercises are used to demonstrate application of skills. In this course, assignments of later modules depends on the successful completion of earlier modules.

- [Zephyr & Nordic SoC Overview](slides/zephyr-nrf52833dk-intro.llms.md)
- [Event-Driven State Machines](slides/event-driven-state-machine.llms.md)
- [Version Control with Git](slides/git-fundamentals.llms.md)
- [C Programming Overview](slides/c-programming.llms.md)
- [Devicetree, GPIO, ISR, Callbacks](slides/zephyr-gpio-isr-callbacks.llms.md)
- [Timers & Work Queues](slides/zephyr-timers.llms.md)
- [Threads & Kernel Events](slides/zephyr-threads-events.llms.md)
- [State Machine Framework](slides/zephyr-smf.llms.md)
- [Analog-to-Digital Conversion (ADC)](slides/zephyr-adc.llms.md)
- [Pulse-Width Modulation (PWM)](slides/zephyr-pwm.llms.md)
- [Serial Communication Protocols: UART, I2C, SPI](slides/zephyr-serial-communication.llms.md)
- [Bluetooth Low Energy (BLE)](slides/zephyr-ble.llms.md)

## Attendance & Participation

Class participation in lecture and utilize lab time with your TAs is strongly encouraged. Lecture will be used to provide skill overview and live demonstrations, many of while will kickstart your efforts for your project. Lab time will be used to access bench lab equipment and the TAs for assistance.

Students are responsible for obtaining missed lecture content from other students in the class. All lecture slides/presented content will be made available online and lectures will be recorded via Panopto and posted to Canvas.

## Assignments & Grading

### Grading

Fundamental knowledge will be assessed with online quizzes and the Nordic DevAcademy Fundamentals lessons.

Lab exercises will focus on implementing key functionality towards the final working device (a wireless ECG and temperature sensor). Each lab exercise will be evaluated with code reviews and technical reports that assess functionality.

All assignment feedback will be posted to your GitLab repository and grades will be posted to Canvas throughout the semester to track your performance.

> **NOTE:**
>
> Dr. Palmeri and the teaching assistants will be leveraging scripts and AI tools to assist with providing timely, thorough and unbiased code and technical report feedback. Dr. Palmeri and the teaching assistants will review all feedback and grades before they are posted.

| Grade Category                                  | Relative Percentage |
|:------------------------------------------------|:--------------------|
| Quizzes & Nordic DevAcademy Modules             | 20%                 |
| Code Reviews                                    | 15%                 |
| Lab Technical Reports                           | 25%                 |
| Final Device Code Review, Presentation & Report | 35%                 |
| Participation                                   | 5%                  |

Grade Distribution {.caption-top .table}

### Course Grade

This course is not “curved” (i.e., a distribution of grades will not be enforced), and a traditional grading scheme will be used (e.g., 90-93 = A-, 94-97 = A, 97-100 = A+).

Failing the course can happen with a cumulative score $<$ 70 (C-).

> **TIP:**
>
> Participation throughout the semester will influence rounding up/down for fractional grades.

### Regrades

Any regrading requests need to be made **within one week of grades for a given assignment being released**. You must make the request via Gradescope and provide a description of why you feel a regrade is appropriate. Requesting a regrade could lead to additional loss of credit when an assignment is re-evaluated.

Some assignments will have an opportunity to be resubmitted based on grading feedback at the discretion of Dr. Palmeri.

### Late Policy / SDAO Accommodations

Each student has three late extensions to use during the semester:

1.  One assignment submitted up to **1 calendar day** late
2.  One assignment submitted up to **2 calendar days** late
3.  One assignment submitted up to **3 calendar days** late

There is no penalty for using these extensions. They are intended for illness, travel, and times when a high workload from other classes prevents you from submitting an assignment on time.

You do not need to request an extension. When an assignment is submitted late, the shortest remaining extension that covers the delay will be applied automatically. Extensions cannot be combined on a single assignment.

Some assignments cannot be submitted late, even with an extension. These are noted in the assignment or listed in this syllabus.

If you will miss an extended period of time due to illness, a family emergency, or a similar event, you must discuss accommodations with Dr. Palmeri **before the original due dates** of any affected assignments, or as soon as possible if an emergency makes advance notice impossible. Otherwise, late submissions not covered by one of the three extensions will not be considered.

SDAO accommodations will be applied to timed, in-class assignments (e.g., exams).

## Duke Community Standard

All students are expected to adhere to all principles of the [Duke Community Standard](https://trinity.duke.edu/undergraduate/academic-policies/community-standard-student-conduct). Violations of the Duke Community Standard will be referred immediately to the Office of Student Conduct. Please do not hesitate to talk with Dr. Palmeri about any situations involving academic honor, especially if it is ambiguous what should be done.

## FAQ

### Can I collaborate with other students?

Engineering is inherently a collaborative field, and in this class, you are encouraged to work collaboratively on your projects. That being said, all of the work that you submit must be generated by you and reflect your understanding of the material.

> **IMPORTANT:**
>
> All resources used in your projects that were developed by another person or company must be properly acknowledged using comments in your code and lab reports. Permitted uses of AI do not need to be acknowledged.

### Can I use AI?

Yes, but only as a learning aid and to help draft **small snippets of code**. The design, logic, analysis, and writing that you submit must be your own.

These rules apply to all AI tools (e.g., ChatGPT, GitHub Copilot, Codex, Claude Code). What matters is how you use a tool, not which one you use.

**You may use AI to:**

- Explain a concept, datasheet, documentation, existing code, or error message
- Look up syntax or draft a few lines of code that you then adapt and test
- Help find a bug in code that you wrote
- Check the spelling and grammar of text that you wrote

**You may not use AI to:**

- Write complete functions, programs, or lab solutions
- Design the overall logic or structure of your code (e.g., state machines)
- Solve assigned circuit analysis or circuit design problems
- Write any descriptive text that you submit (e.g., report sections, figure captions, `README` files, presentation text)
- Create or alter data, measurements, or test results
- Complete in-person assessments (e.g., exams, lab practicals, code reviews)

| Okay | Not okay |
|:---|:---|
| “What is the syntax for a `switch` statement in C?” | “Write a state machine that meets these lab requirements.” |
| “Show me how to label the axes of a Matplotlib plot.” | “Write a script that does all of the analysis for this lab.” |
| “What does this compiler error mean?” | Having an AI agent edit your project until it builds and passes its tests |
| “Explain how a voltage divider works.” | “Solve for the output voltage of this homework circuit.” |
| “Are there any grammar errors in this paragraph that I wrote?” | “Write the discussion section for these results.” |

Examples of AI use {.caption-top .table}

You do not need to disclose permitted uses of AI. You are responsible for verifying everything that you submit, and you must be able to explain it without AI assistance. Dr. Palmeri may ask you to do so for any assignment.

> **IMPORTANT:**
>
> Misuse of AI will result in the **loss of all credit for the assignment**.

If you are not sure if a use of AI is allowed, ask **before** you submit the assignment.
