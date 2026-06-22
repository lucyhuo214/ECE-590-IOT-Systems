import spidev
import time

# Create SPI object
spi = spidev.SpiDev()
spi.open(0, 0)  # (bus, device)

# Configure SPI settings (optional)
spi.max_speed_hz = 1000000  # Set SPI clock speed to 1 MHz (can be adjusted as needed)
spi.mode = 0  # Set SPI mode (0, 1, 2, or 3)

try:
    while True:
        # Enable SPI device
        spi.xfer([0x00])  # Send dummy byte to initiate SPI communication

        # Read SPI data
        rx_data = spi.readbytes(1)  # Read 1 byte of SPI data

        if rx_data:
            print("Received SPI data:", rx_data[0])
        else:
            print("No SPI data available")

        # Wait for 1 second
        time.sleep(1)

except KeyboardInterrupt:
    print("SPI read stopped by user")
finally:
    spi.close()  # Close SPI connection when done