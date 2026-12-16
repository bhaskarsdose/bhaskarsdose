<a href="https://github.com/bhaskarsdose/bhaskarsdose/blob/main/tools/vase.py"><picture><source media="(prefers-color-scheme: dark)" srcset="art/vase-dark.svg"><img align="left" width="392" src="art/vase-light.svg" alt="A clay vase printed from my GitHub contributions, one layer a month since May 2018: a full belly in 2019 to 2021, a slim neck from 2022 to 2025, and a rim that flares in 2026. Copper marks the days with contributions, and a nozzle stands over this month's layer."></picture></a>

I am **Bhaskar Dutt**, a PhD fellow in Human-Centred Computing at the University of Copenhagen, advised by [Dr Daniel Ashbrook](http://www.danielashbrook.com/).

I make everyday objects **interactive from the material up**: a mug that senses your touch, a vessel that heats itself, with no electronics added on. The same material that gives the object its strength, heat tolerance and shape also does the sensing and carries the power.

<mark>I am looking for a postdoc position from autumn 2027.</mark> My [research statement](https://www.bhaskar-dutt.com/files/Bhaskar_Dutt_Research_Statement.pdf) says what I want to do next, and you can reach me at [bd@di.ku.dk](mailto:bd@di.ku.dk).

**The vase** is my GitHub history, printed in clay. Each layer is one month, from the first at the foot to this one at the rim. It is wide where I was busy here, and copper marks the days. The slim neck is 2022 to 2025: I moved to Copenhagen for the PhD and made things out of plastic and porcelain instead of repositories. The nozzle stands over today, and the vase is printed anew every morning.

<sub><!-- contributions -->382 contributions on 92 days since May 2018, 103 of them this year.<!-- /contributions --><br><!-- repositories -->20 public repositories of my own, most of them in C++, Python, Swift and C.<!-- /repositories --></sub>

[Website](https://www.bhaskar-dutt.com) · [Papers](https://www.bhaskar-dutt.com/#publications) · [CV](https://github.com/bhaskarsdose/Bhaskar-CV) · [Scholar](https://scholar.google.com/citations?user=TYxeYSoAAAAJ&hl=en) · [LinkedIn](https://www.linkedin.com/in/bhaskarsdose/)

<br clear="left">

### What I work on

Today we make things interactive by adding electronics onto them, with the object serving only as a housing. Three barriers keep an object's own material from carrying its interaction, and my dissertation takes them on in turn, each in a different material.

<p align="center"><a href="https://www.bhaskar-dutt.com/#impedius"><picture><source media="(prefers-color-scheme: dark)" srcset="art/signals-dark.svg"><img width="282" src="art/signals-light.svg" alt="Signals, in 3D-printed plastic: a copper line runs through a round printed resistor and a capacitor flap."></picture></a><a href="https://www.bhaskar-dutt.com/#porcelain"><picture><source media="(prefers-color-scheme: dark)" srcset="art/materials-dark.svg"><img width="282" src="art/materials-light.svg" alt="Materials and process, in porcelain with copper inside: the same line climbs through the wall of a cup and warms it."></picture></a><a href="https://doi.org/10.1145/3830397.3841704"><picture><source media="(prefers-color-scheme: dark)" srcset="art/form-dark.svg"><img width="282" src="art/form-light.svg" alt="Form, in soft woven strips: the line becomes one strip of a moving woven sheet, which lights up where it is touched."></picture></a></p>

**Signals.** Ordinary touch hardware collapses everything in a circuit into one number, its impedance:

$$Z = R + j\left(\omega L - \frac{1}{\omega C}\right)$$

[Impedius](https://www.bhaskar-dutt.com/#impedius) reads the parts of that number separately. A resistor and a capacitor, printed as plain geometry, can then share the same two wires and each still report its own value, with no batteries or chips in the object. Over 96 printed samples the mean error was 4.63 pF for the capacitors and 13.85 kΩ for the resistors.

**Materials and process.** The kiln that makes ceramic durable destroys embedded conductors. I carry copper structures through the kiln inside porcelain prints, so that one fired object is at once vessel, heater, sensor and circuit. It began as my [MSc thesis](https://doi.org/10.5281/zenodo.21270339), where a single-nozzle clay printer learned to print both materials, and continues in work now under review at CHI 2027.

**Form.** The soft, complex shapes we most want to touch break fixed electrode layouts. In ongoing work I join soft conductive and non-conductive strips, so that the same weave that forms a deformable 3D object also forms its touch-sensing layout.

The full argument is in [From Plastic to Porcelain and Beyond](https://doi.org/10.1145/3830397.3841704), my UIST 2026 Doctoral Symposium paper. My background is electrical and electronics engineering, so I care especially about **passive, batteryless interaction**.

### Projects

<a href="https://www.bhaskar-dutt.com/#porcelain"><img width="100%" src="art/photos/porcelain.jpg" alt="Fired and glazed porcelain pieces on a white table: a planter, a lamp, a hedgehog, a mug, a kettle on its plate and a cup."></a>

**[Metal and porcelain, printed together](https://www.bhaskar-dutt.com/#porcelain)** · current PhD work<br>Everyday ceramic objects that sense touch or heat themselves through their own walls. A paper is under review at CHI 2027; the details open once the decision is confirmed.

<br>

<a href="https://www.bhaskar-dutt.com/#impedius"><img align="left" width="300" src="art/photos/impedius.webp" alt="Two 3D-printed buttons marked R and C, wired in a chain with crocodile clips."></a>

**[Impedius](https://www.bhaskar-dutt.com/#impedius)** · TEI 2025<br>Senses several resistance and capacitance values within a single circuit. Both buttons in the picture sit on the same two wires.

[Paper](https://doi.org/10.1145/3689050.3704949) · [Video](https://www.youtube.com/watch?v=aaT_SeJ6O8E) · [Toolkit](https://github.com/GraphiteD/Impedius-Toolkit)

<br clear="left">

<a href="https://www.bhaskar-dutt.com/#fedt"><img align="left" width="300" src="art/photos/fedt.webp" alt="A hand measuring small printed cubes with digital calipers."></a>

**[FEDT](https://www.bhaskar-dutt.com/#fedt)** · UIST 2025<br>An open tool, and a small language under it, for designing and executing fabrication experiments in HCI. We used it to model 42 experiments from 10 papers.

[Paper](https://doi.org/10.1145/3746059.3747739) · [Video](https://www.youtube.com/watch?v=hNovD32BFOU) · [Code](https://github.com/valkyriesavage/FEDT)

<br clear="left">

<a href="https://www.bhaskar-dutt.com/#thesis"><img align="left" width="300" src="art/photos/thesis.webp" alt="A ceramic circuit board powering four green LEDs along its edge."></a>

**[Metal infused FDM clay 3D printing](https://www.bhaskar-dutt.com/#thesis)** · MSc thesis, 2025<br>Two ways to make a single-nozzle clay printer print porcelain and copper in one object, and what that makes possible: a ceramic circuit board (in the picture), a heating pad, a touchpad and a bunny mug.

[Thesis](https://doi.org/10.5281/zenodo.21270339)

<br clear="left">

<a href="https://www.bhaskar-dutt.com/#kawach"><img align="left" width="300" src="art/photos/kawach.webp" alt="Four orange and black 3D-printed skins that turn a phone into desk objects: an hourglass, a clock, a forest and a stack of blocks."></a>

**[Kawach](https://www.bhaskar-dutt.com/#kawach)** · DIS 2024<br>Tangible skins that disguise a smartphone as an everyday object, so that it distracts less.

[Paper](https://doi.org/10.1145/3656156.3663696) · [Video](https://www.youtube.com/watch?v=iCtKYksBE7U)

<br clear="left">

<p align="center"><a href="https://www.bhaskar-dutt.com/#resrecon"><img width="134" src="art/pieces/rrmain.webp" alt="The main cube of ResRecon"></a> <a href="https://www.bhaskar-dutt.com/#resrecon"><img width="134" src="art/pieces/rrjoystick.webp" alt="The joystick module of ResRecon"></a> <a href="https://www.bhaskar-dutt.com/#captibles"><img width="134" src="art/pieces/globe.webp" alt="The globe of Captibles"></a> <a href="https://www.bhaskar-dutt.com/#captibles"><img width="134" src="art/pieces/catpen.webp" alt="The cat pen holder of Captibles"></a> <a href="https://www.bhaskar-dutt.com/#captibles"><img width="134" src="art/pieces/denture.webp" alt="The denture model of Captibles"></a> <a href="https://www.bhaskar-dutt.com/#captibles"><img width="134" src="art/pieces/house.webp" alt="The house of Captibles"></a></p>

**[ResRecon](https://www.bhaskar-dutt.com/#resrecon)** · 3D-printed input devices that can be rearranged, stacked and connected on regular touch screens. [Video](https://www.youtube.com/watch?v=wz3VBCJK4p4) · [Code](https://github.com/bhaskarsdose/Resrecon)

**[Captibles](https://www.bhaskar-dutt.com/#captibles)** · 3D-printed everyday objects that bring rich, tangible functionality to smartphones. [Video](https://www.youtube.com/watch?v=zxb4_EOf59Y) · [Repository](https://github.com/bhaskarsdose/Captibles)

**[pitARa](https://www.bhaskar-dutt.com/#pitara)** · a tangible toolkit that helps children of different ages with problem solving: one cube that senses touch, motion and sound, and skins that turn it into a ball, a dinosaur or a spaceship.

### Code from before the PhD

Embedded systems and robots, 2018 to 2021.

- **[Thirsty Crow](https://github.com/bhaskarsdose/E-yrc-2019-crow-bot)** · a robot that finds the shortest way through an arena, with augmented reality on top. National finalist, e-Yantra 2018, IIT Bombay.
- **[Wi-Fi walkie-talkie](https://github.com/bhaskarsdose/Wi-Fi-Walkie-Talkie)** · voice over Wi-Fi between police units, in place of two-way radios. First place, Delhi Police Hackathon 2019.
- **[Self-balancing robot](https://github.com/bhaskarsdose/LQR-Bases-Self-Balancing-Bot)** · keeps its balance with an LQR controller, modelled in Octave.
- **[LoRa mesh](https://github.com/bhaskarsdose/Lora-Mesh)** · sensor nodes, a mesh between them and a cheap ESP32 gateway, for measuring the air on the IIT Delhi campus.
- **[RTK server](https://github.com/bhaskarsdose/RTK-Server)** · passes position corrections to a drone's flight controller over MAVLink, for flying in formation. [The same over LoRa](https://github.com/bhaskarsdose/Lora-Telemetry-V1.0).
- **[BNO055 for ESP-IDF](https://github.com/bhaskarsdose/BNO055-IDF)** · an orientation sensor on an ESP32.
- **[Flight controller lights](https://github.com/bhaskarsdose/Ardupilot-WS2812b-led-control)** · LED strips driven by ArduPilot's own firmware.

### What I work with

**Making** · clay and plastic 3D printing, conductive filament and copper, kiln firing, Fusion 360<br>**Sensing** · impedance and LCR measurement, capacitive and resistive touch<br>**Electronics** · ESP32, Arduino, Raspberry Pi, LoRa, flight controllers, circuit boards<br>**Code** · Python, C and C++, MATLAB and Octave, Swift

### Also

PhD Community Award 2024, Department of Computer Science, University of Copenhagen. Reviewer for CHI, UIST, TEI, DIS and IMWUT. Student Volunteer Chair of SCF 2024. And I run, not fast: the Copenhagen Marathon in 2024 was the longest so far.

<sub>The vase and the copper line are drawn by [two small Python scripts](https://github.com/bhaskarsdose/bhaskarsdose/tree/main/tools) in this repository.</sub>

<!--
How to change this page (this note is not shown):
- Words and links: edit them here and save. They are on your profile a minute later.
- The two sentences between the "contributions" and "repositories" marks, and the vase, are written by tools/vase.py every
  morning (Actions, "Print the vase"; the button "Run workflow" there does it at once).
- Pictures are in art/photos and art/pieces. The copper line is drawn by tools/materials.py.
- Keep each block with a picture inside a link on one single line, otherwise GitHub shows everyone the light version.
-->
