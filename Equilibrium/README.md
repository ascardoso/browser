# Equilibrium 0.1

A listening instrument that blends what's going on inside you with the world around you. A single HTML file with nothing to install.

**[Open it online](https://ascardoso.github.io/browser/Equilibrium/Equilibrium.html)**

- **Inside:** a drone, a heartbeat and plucked notes, driven by body signals such as heart rate, breathing and movement. Most of the signals are simulated: you set them with sliders, or play a scenario of someone walking and then sitting down. **Drone level** sets how loud the chord that follows the breathing is. **Drone pitch** moves its lowest note between 41 and 330 Hz.
- **Outside:** the microphone, a recording you load, or a synthesized park, rain or city street. Its loudness and brightness change the plucked notes.
- **The mix pad:** left and right balance inside and outside. Up and down go from subtle to immersive.

## Real movement and weather

- **Use phone movement** sets the movement slider from the phone's motion sensors. Keep the page open and the phone unlocked. The readings stay on the phone.
- **Use local weather** sets the temperature slider to the current outdoor temperature. It asks for your location, rounds it to about 10 km, and sends that to [Open-Meteo](https://open-meteo.com/), which supplies the weather data. Nothing is sent unless you tap the button.

## Using the microphone

1. Put on headphones, wired if you can. Through speakers the mic feeds back, and Bluetooth headphones may drop to a lower quality while the mic is on.
2. Start with the volume low.
3. Tap **Live mic** and allow the microphone.

Choose another world to turn the mic off. On an iPhone, turn off silent mode if you hear nothing, and keep the page open: locking the phone stops the sound.

The mic sound is processed in your browser. It is not recorded or uploaded.

The microphone needs a secure page: use the online version, or serve the folder locally as described in the [main README](https://github.com/ascardoso/browser#quick-start).

This is an experiment in listening, not a medical or wellness device.
