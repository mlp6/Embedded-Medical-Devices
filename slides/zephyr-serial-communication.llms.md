# Zephyr: Serial Communication

BME554L - Fall 2026

Author

Affiliation

Dr. Mark Palmeri, M.D., Ph.D.

Duke University

Published

November 8, 2026

# Serial vs. Parallel

## What is **Serial** Communication?

Send data one bit at a time, sequentially, over a single wire; in contrast to parallel communication, where multiple bits are sent as a whole, on multiple wires.

Common examples:

- RS-232
- USB
- SATA/SCSI
- PS/2
- Ethernet
- HDMI/DVI
- PCIe (not PCI!)

------------------------------------------------------------------------

![](images/serial-comm/Serial_and_Parallel_Data_Transmission.svg.png)

## Why Serial over Parallel?

- Parallel communication can communicate more bits / clock cycle, but serial links can be clocked much faster.
- No clock skew between bits
- Fewer cables / connections (cheaper)
- Better isolation from noise / interference / crosstalk

## Universal Asynchronous Receiver/Transmitter (UART)

UART is an **asynchronous** serial communication protocol. It is a common peripheral on microcontrollers, and is used to communicate with other devices, such as sensors, over a serial link.

![](images/serial-comm/UART_Timing_Diagram.png)

- `Start bit` is usually `LOW`, followed by 8 bits of data.
- A `parity` bit–conveying an even of odd data stream–can be used for error checking.

## Tx/Rx without Flow Control

![](images/serial-comm/UART_Tx_Rx.png)

- `RX` senses the start bit and then stores the subsequent bits in a shift register (making a “word”).
- The data *baud* rate between `TX:RX` needs to be established between the two devices. This is typically 9600 or 115200 bits/s.

## Tx/Rx with Flow Control

![](images/serial-comm/UART_Tx_Rx_FlowControl.png)

- `RTS` (Request to Send)
- `CTS` (Clear to Send)
- UART ISRs are triggered by `RTS` and `CTS` events.
- High-priority event helps avoid missing data, but can cause starvation of other tasks.
- Low-priority event can cause data loss, but allows other tasks to run.
- Multi-threaded RTOS can be much more robust than a single-threaded super-loop system.

## UART Firmware API Events

![](images/serial-comm/UART_API.png)

## Inter-Integrated Circuit (I2C)

![](images/serial-comm/I2C.png)

- Widely-used 2-wire serial communication protocol.
- Limited to short distances.
- `SCL`: serial clock
- `SDA`: serial data
- Common data communication rates: 100, 400, & 1000 kbps
- Access data using simple `read()` and `write()` functions.
- Multiple devices, with unique addresses, can be connected to the same bus.

## Alternative Master/Slave Terminology

![](images/serial-comm/I2C_AltTerm.png)

- Primary/Secondary
- Controller/Peripheral
- Controller/Responder
- Parent/Child

## Nordic TWI (Two-Wire Interface)

Nordic’s I2C implementation is called TWI (Two-Wire Interface).

## UART vs. I2C

- UART is a point-to-point protocol, while I2C is a multi-point protocol.
- UART is asynchronous (2-way communication, full duplex), while I2C is synchronous (half duplex, needs `CLK`).
- Both are “slow”, but I2C is faster.
- UART is simpler to implement, but I2C is more robust.

## SenseWire (I3C)

- 2-pin superset of I2C (backward compatible)
- Lower power and space requirements
- Higher data rates
- Dynamic address assignment
- “Hot” peripheral connection

## Serial Peripheral Interface (SPI)

![](images/serial-comm/SPI.png)

- Like I2C, but allow for full duplex (concurrent send/receive of data).
- Needs 4 wires:
  - `MOSI`: master out, slave in
  - `MISO`: master in, slave out
  - `SCLK`: serial clock
  - `SS`: slave select (`LOW` to select)
- `SS` instead of device address

## I2C vs. SPI

- Higher data speeds than I2C (e.g., SD card)
- More complicated connectivity scheme for multiple peripherals

## Zephyr: Sensors

- The reading of data from sensors is so common that Zephyr provides a common API for accessing them.
- **Channels:** measurable quantities (e.g., temperature, humidity, acceleration, etc.)

## Fetching & Getting Data

- **Fetching** data from a sensor is done using [`sensor_sample_fetch()`](https://docs.zephyrproject.org/latest/hardware/peripherals/sensor.html#c.sensor_sample_fetch) function. Fetching stores the data in a buffer on the sensor.
- **Getting** data from the sensor is then done using [`sensor_sample_get()`](https://docs.zephyrproject.org/latest/hardware/peripherals/sensor.html#c.sensor_channel_get). Getting reads the data from the buffer and returns it to the user.
  - A sensor can have multiple channels, and each channel can have multiple samples.
  - Sensor channels are specified using a `sensor_channel` enum: [`sensor_channel`](https://docs.zephyrproject.org/latest/doxygen/html/group__sensor__interface.html#gaaa1b502bc029b10d7b23b0a25ef4e934)
- [`sensor_value`](https://docs.zephyrproject.org/latest/hardware/peripherals/sensor.html#c.sensor_value) struct of 2 ints
  1.  `int32_t val1`: integer part of value
  2.  `int32_t val2`: fractional part of value

## Helper Functions

- Helper functions exist to convert values (units, struct -\> float, etc.)
- [`sensor_value_to_float()`](https://docs.zephyrproject.org/latest/doxygen/html/group__sensor__interface.html#ga2ad1fc2abd1c8c38e7de6e99fa5c1f20)

# Example Firmware

## Example Connection of MCP9808 Temperature Sensor

![](images/serial-comm/mcp9808.png)

| Breakout Board | DK GPIO Pin |
|----------------|-------------|
| `SDA`          | `P0.26`     |
| `SCL`          | `P0.27`     |
| `Vdd`          | `VDD`       |
| `GND`          | `GND`       |

[MCP9808 Temperature Sensor](https://www.adafruit.com/product/1782)

- `A0`, `A1`, `A2` are address pins, which can be used to set the I2C address of the device. In this example, they are all connected to `GND`, so the I2C address is `0x18`.
- `Alert` can be used to trigger an interrupt when the temperature exceeds a threshold.

------------------------------------------------------------------------

### `prf.conf`

``` c
CONFIG_SENSOR=y
```

### `nrf52833dk_nrf52833.overlay`

``` c
/* I2C Pin Mapping
SCL: P0.27
SDA: P0.26
*/
&i2c0 {
    mcp9808@18{
        compatible = "jedec,jc-42.4-temp";
        reg = <0x18>;
        status = "okay";
    };

};
```

## `main.c`

``` c
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/logging/log.h>
#include <zephyr/drivers/sensor.h>  // prf.conf -> CONFIG_SENSOR=y
#define MEASUREMENT_DELAY_MS 1000 
LOG_MODULE_REGISTER(main, LOG_LEVEL_DBG);

int read_temperature_sensor(const struct device *temp_sensor, float *temperature_degC);

// the microchip,mcp9808 cannot be accessed in the DT by alias
// instead, have to directly access the node name, with comma replaced by underscore
const struct device *const temp_sensor = DEVICE_DT_GET_ONE(jedec_jc_42_4_temp);

static float temperature_degC;

int main(void) {
 
    int ret;
 
    if (!sensor_is_ready_dt(&temp_sensor)) {
        LOG_ERR("Temperature sensor is not ready");
        return -ENODEV;
    }
    else {
        LOG_INF("Temperature sensor is ready");
    }
    // read the temperature every MEASUREMENT_DELAY_MS
    while (1) {
        ret = read_temperature_sensor(temp_sensor, &temperature_degC);
        if (ret != 0) {
            LOG_ERR("There was a problem reading the temperature sensor (%d)", ret);
            return ret;
        }
        
        // make sure CONFIG_CBPRINTF_FP_SUPPORT=y is set in `prf.conf` for float support
        LOG_INF("Temperature: %f", (double)temperature_degC);
        k_msleep(MEASUREMENT_DELAY_MS);
    }
    return 0;
}
int read_temperature_sensor(const struct device *temp_sensor, float *temperature_degC) {
    /*  Fetch-n-get temperature sensor data
        INPUTS:
            temp_sensor (const struct device *) - temperature sensor device
            temperature_degC (float *) - pointer to store temperature in degrees Celsius
        RETURNS:
            0 - success
            Otherwise, error code
    */
    struct sensor_value sensor_vals = {.val1 = 0, .val2 = 0};
    int err = sensor_sample_fetch(temp_sensor);
    if (err != 0) {
        LOG_ERR("Temperature sensor fetch(): %d", err);
        return err;
    }
    else {
        err = sensor_channel_get(temp_sensor, SENSOR_CHAN_AMBIENT_TEMP, &sensor_vals);
        if (err != 0) {
            LOG_ERR("Temperature sensor get(): %d", err);
            return err;
        }
    }
        
        // data returned in kPa
        *temperature_degC = sensor_value_to_float(&sensor_vals);
        LOG_INF("Temperature (deg C): %f", (double)*temperature_degC);
        return 0;
}
```

## Sensor Threshold Alerts

### Firmware

[Sensor attributes](https://docs.zephyrproject.org/latest/hardware/peripherals/sensor/attributes.html) can be used to set thresholds for alerts. For example, the MCP9808 has `SENSOR_ATTR_UPPER_THRESH` and `SENSOR_ATTR_LOWER_THRESH` attributes, which can be set to a temperature values.

### Hardware Interrupt

The `MCP9808` has an `Alert` pin, which can be used to trigger an interrupt when the temperature exceeds a threshold. This pin can be connected to a GPIO pin on the DK, and an ISR can be used to handle the interrupt.

Example firmware for setting the upper threshold and handling the interrupt is shown below.

Devicetree overlay for the MCP9808 with the `Alert` pin connected to `P0.11`:

``` c
&i2c0 {
    status = "okay";

    mcp9808: mcp9808@18 {
        compatible = "microchip,mcp9808";
        reg = <0x18>;
        status = "okay";
        int-gpios = <&gpio0 11 GPIO_ACTIVE_LOW>;
    };
};
```

In `prj.conf`:

    CONFIG_I2C=y
    CONFIG_SENSOR=y
    CONFIG_GPIO=y
    CONFIG_MCP9808=y
    CONFIG_MCP9808_TRIGGER=y

Firmware:

``` c
static void temp_alert_handler(
    const struct device *dev,
    const struct sensor_trigger *trigger)
{
    printk("MCP9808 temperature alert!\n");
}

static const struct sensor_trigger temp_trigger = {
    .type = SENSOR_TRIG_THRESHOLD,
    .chan = SENSOR_CHAN_AMBIENT_TEMP,
};

int ret = sensor_trigger_set(sensor,
                             &temp_trigger,
                             temp_alert_handler);
```

## Resources

- [Wikipedia: Serial Communication](https://en.wikipedia.org/wiki/Serial_communication)
- [DevAcademy: UART](https://academy.nordicsemi.com/lessons/lesson-4-serial-communication-uart/)
- [DevAcademy: I2C](https://academy.nordicsemi.com/lessons/lesson-6-serial-com-i2c/)
- [All About Circuits: Master / Slave Terminology Reexamind](https://www.allaboutcircuits.com/news/how-master-slave-terminology-reexamined-in-electrical-engineering/)
- [Zephyr: Sensors](https://docs.zephyrproject.org/latest/hardware/peripherals/sensor.html)
- [Zephyr: Sensor Channels](https://docs.zephyrproject.org/latest/doxygen/html/group__sensor__interface.html#gaaa1b502bc029b10d7b23b0a25ef4e934)
- [GitHub: Zephyr MPR Sensor Sample](https://github.com/zephyrproject-rtos/zephyr/tree/main/samples/sensor/jc42)
