# Pulse Width Modulation (PWM) Lab

BME554L - Fall 2026 - Palmeri

Lab

Author

Dr. Mark Palmeri, M.D., Ph.D.

Published

November 8, 2026

## Learning Objectives

- Implement a steady-state PWM output to control “intensity” over a finite dynamic range.

- Implement a time-series-modulated PWM output.

## Git Best Practices

- Use best practices for version control (branching, commit messages, etc.).
- Do all development on a dedicated branch that is merged into `main` once it is functional.
- Commits should be very specific to the changes/additions you are making to your code. This will help you and others understand what you did and why you did it.\
- On a given development branch, try to implement one small piece of functionality at a time, commit it, and then move on to the next piece of functionality.

> **IMPORTANT:**
>
> You do not want one, monolithic git commit right before you submit your project.

## Teamwork

Use the same git workflow with your teammate that was described in the [ADC Lab: Teamwork](../labs/zephyr-adc-lab.llms.md#teamwork) section.

## Firmware Expectations

- All firmware should be written using the **State Machine Framework**.

- Choose your states for each part as a firmware engineer would, using what you have learned so far this semester.

- Timers, work queues, callbacks, and interrupts should be used as appropriate.

- All good coding practices developed this semester should be followed.

- Use logging to display state information and other relevant information, warnings, and errors. Debugging log messages can remain in the code, but the logging level should be submitted at the `INF` level.

- Update your state and sequence diagrams to match your firmware implementation.

> **TIP:**
>
> Do all development for this lab on section-specific development branches.

## Steady-State PWM Output

Do this section on a development branch called `pwm-steady-state`.

### Firmware Functional Specifications

> **NOTE:**
>
> Selectively keep ADC lab functionality to help complete the tasks below, but you do not have to keep any ADC lab functionality that isn’t necessary for this lab.

- Using the ADC lab functionality to read a DC voltage on `AIN0`, map this read DC voltage to scale the maximum brightness of `LED2` using a PWM output.

> **TIP:**
>
> - If `AIN0` = 0 V, then `LED2` should be off (0% duty cycle).\
> - If `AIN0` = 1.5 V, then `LED2` should be at 50% brightness (50% duty cycle).
> - If `AIN0` = 3 V, then `LED2` should be at maximum brightness (100% duty cycle).\

- Update your state diagram to include the new functionality.

### Testing

- Quantify the linearity of the maximum brightness of `LED2` as a function of `AIN0` voltage ranging from 0-3 V.

- Present your data and analysis in the technical report Jupyter notebook called `testing/testing_pwm.ipynb`.

> **TIP:**
>
> Remember that LEDs on the DK are `ACTIVE_LOW`.

### Commit-n-Merge Steady-State PWM

- Merge your completed `pwm-steady-state` branch into your `main` branch using a Merge Request on Gitlab.

- Create an annotated tag of your `main` branch with all part of this lab merged in called `v3.0.0`.

## Sinusoidal Modulation of PWM Output

> **TIP:**
>
> Do this section on a development branch called `pwm-sinusoid`, branched off of `main` after `pwm-steady-state` was merged.

### Firmware Functional Specifications

- Modulate the brighness of `LED3` to match sampling a 2-second, 10 Hz, 2 V peak-to-peak differential sinusoidal voltage on `AIN1` and `AIN2` after pressing `BUTTON2`.

> **TIP:**
>
> Remember to add a DC offset of `VDD`/2 to your input signal so that the signal is within the common-mode voltage range of the ADC.

- `LED3` should have its brightness modulated with as little latency as possible with respect to the input voltage. In other words, the brightness of `LED3` should follow the input sinusoid as closely as possible in time.

> **IMPORTANT:**
>
> The blocking nature of a syncronous buffered acquisition scheme is not amenable to realtime modulation of the PWM output. Consider using the aynchronous ADC sampling approach with a callback to update the PWM duty cycle after each sampling event or a timer-based, single-sample acquisition approach.

> **TIP:**
>
> - Be cognizant of your sampling rate, PWM on-time period update rate and the PWM clock period relative to your input signal.
>
> - There are several ways to implement the 2-second sampling period, including using a monostable timer or counting the number of samples taken at a known sampling rate. Make a purposeful decision in how you implement this functionality.

- Set the minumum and maximum sinusoidal brightnesses to be PWM duty cycles of 0 and 100%, respectively.

- Update your state and sequence diagrams to include the new functionality.

### Testing

- Add the following testing to your `testing/testing_pwm.ipynb` Jupyter notebook.

- Using the oscilloscope, concurrently measure your input sinusoidal signal (what is differentially input to `AIN1` and `AIN2`) and the output PWM signal on `LED3`.

> **TIP:**
>
> You will need to low pass filter your modulated PWM output to see a smooth sinusoidal output. You can do this using the LPF `Math` mode on the oscilloscope with an appropriate cutoff frequency (relative to the frequency of the input sinusoid) and sampling window (capturing multiple cycles of the sinusoid). Remember to also adjust the offset to match the offset of the PWM signal.

- On the oscilloscope, measure:

  1.  The frequency of your low-pass-filtered PWM signal, and

  2.  The phase difference between the PWM sinusoid and your input signal.

  3.  Capture a screen shot of the oscilloscope showing both signals and these two measured quantities.

- Present your data and analysis in your Jupyter notebook.

- Discuss the accuracy of your PWM frequency and the latency (phase lag) of your system and how you could improve it in the future.

> **TIP:**
>
> Remember that your PWM signal is inverted from the input signal when interpreting your phase lag measurement.

### Commit-n-Merge Modulated PWM

- Merge your completed `pwm-sinusoid` branch into your `main` branch using a Merge Request on Gitlab.

- Create an annotated tag of your `main` branch with all part of this lab merged in called `v3.1.0`.

- Create an Issue for Dr. Palmeri to review this PWM lab, assigning it the `Review` label.

## How to Ask for Help

1.  If you have a general / non-coding question, you should ask your TAs / Dr. Palmeri on Ed to allow any of them to respond in a timely manner.
2.  Push you code to your GitLab repository, ideally with your active development on a non-`main` branch.
3.  Create an [Issue](https://docs.gitlab.com/ee/user/project/issues/) in your repository.
    - Add as much detail as possible as to your problem, and add links to specific lines / section of code when possible.
    - Assign the label “Bug” or “Question”, as appropriate.
    - Be sure to specify what branch you are working on.
    - Assign the Issue to one of the TAs.
    - If your TA cannot solve your Issue, they can escalate the Issue to Dr. Palmeri.
4.  You will get a response to your Issue, and maybe a new branch of code will be pushed to help you with some example syntax that you can use `git diff` to visualize.
