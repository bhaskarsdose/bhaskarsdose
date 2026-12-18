<a href="https://github.com/bhaskarsdose/bhaskarsdose/blob/main/tools/vase.py"><picture><source media="(prefers-color-scheme: dark)" srcset="art/vase-dark.svg"><img align="left" width="392" src="art/vase-light.svg" alt="A clay vase printed from my GitHub contributions, one layer a month since May 2018: a full belly in 2019 to 2021, a slim neck from 2022 to 2025, and a rim that flares in 2026. Copper marks the days with contributions, and a nozzle stands over this month's layer."></picture></a>

I am **Bhaskar Dutt**, a PhD fellow in Human-Centred Computing at the University of Copenhagen, advised by [Dr Daniel Ashbrook](http://www.danielashbrook.com/).

I make everyday objects **interactive from the material up**, for example a mug that senses your touch or a vessel that heats itself. Instead of adding electronics onto an object, I use the material it is made of to do the sensing and carry the power.

<mark>I am looking for a postdoc position from autumn 2027.</mark> What I want to do next is in my [research statement](https://www.bhaskar-dutt.com/files/Bhaskar_Dutt_Research_Statement.pdf), and you can reach me at [bd@di.ku.dk](mailto:bd@di.ku.dk).

**The vase** is my GitHub history. Each layer is one month, starting from the bottom, and copper marks the days when I did something here. It gets slim from 2022 to 2025, when I moved to Copenhagen for the PhD and did not put much on GitHub. A script prints it again every day.

<sub><!-- contributions -->394 contributions on 93 days since May 2018, 115 of them this year.<!-- /contributions --><br><!-- repositories -->20 public repositories of my own, most of them in C++, Python, Swift and C.<!-- /repositories --></sub>

[Website](https://www.bhaskar-dutt.com) · [Papers](https://www.bhaskar-dutt.com/#publications) · [CV](https://github.com/bhaskarsdose/Bhaskar-CV) · [Scholar](https://scholar.google.com/citations?user=TYxeYSoAAAAJ&hl=en) · [LinkedIn](https://www.linkedin.com/in/bhaskarsdose/)

<br clear="left">

### What I work on

Every material has electrical properties, and I want to use them for interaction. So far I have worked with plastic, porcelain and soft woven strips, and each one is hard for a different reason.

<p align="center"><a href="https://www.bhaskar-dutt.com/#impedius"><picture><source media="(prefers-color-scheme: dark)" srcset="art/signals-dark.svg"><img width="282" src="art/signals-light.svg" alt="Signals, in 3D-printed plastic: a copper line runs through a round printed resistor and a capacitor flap."></picture></a><a href="https://www.bhaskar-dutt.com/#porcuprint"><picture><source media="(prefers-color-scheme: dark)" srcset="art/materials-dark.svg"><img width="282" src="art/materials-light.svg" alt="Materials and process, in porcelain with copper inside: the same line climbs through the wall of a cup and warms it."></picture></a><a href="https://doi.org/10.1145/3830397.3841704"><picture><source media="(prefers-color-scheme: dark)" srcset="art/form-dark.svg"><img width="282" src="art/form-light.svg" alt="Form, in soft woven strips: the line becomes one strip of a moving woven sheet, which lights up where it is touched."></picture></a></p>

**Signals.** Commercial touch hardware mixes everything in a circuit into one number, its impedance:

$$Z = R + j\left(\omega L - \frac{1}{\omega C}\right)$$

[Impedius](https://www.bhaskar-dutt.com/#impedius) reads the parts of that number separately. So a printed resistor and a printed capacitor can share the same two wires, and each one still gives its own value, with no batteries or chips in the object. Over 96 printed samples the mean error was 4.63 pF for the capacitors and 13.85 kΩ for the resistors.

**Materials and process.** Ceramic is durable and can take heat, but the kiln destroys any electronics you put inside it. So I print porcelain with copper inside that survives the firing, and the finished object can sense touch or heat itself. It started with my [MSc thesis](https://doi.org/10.5281/zenodo.21270339) and is now my main project, [PorCuPrint](https://www.bhaskar-dutt.com/#porcuprint) (CHI 2027).

**Form.** Soft things bend and stretch, but touch sensing needs electrodes that stay in place. In my ongoing work I join soft conductive and non-conductive strips, so the weave that gives the object its shape also senses touch.

The longer version is in my UIST 2026 Doctoral Symposium paper, [From Plastic to Porcelain and Beyond](https://doi.org/10.1145/3830397.3841704). My bachelor's is in Electrical & Electronics Engineering, and with that background I care especially about **passive, batteryless interaction**.

### Projects

<a href="https://www.bhaskar-dutt.com/#porcuprint"><img width="100%" src="art/photos/porcuprint.jpg" alt="Fired and glazed porcelain pieces on a white table: a plant pot, a lamp, a porcupine, a mug, a kettle on the cooktop and a cup."></a>

**[PorCuPrint](https://www.bhaskar-dutt.com/#porcuprint)** · CHI 2027<br>Everyday ceramic objects that sense touch or heat themselves. The paper will appear at CHI 2027, and you can download the five models on my website.

<br>

<a href="https://www.bhaskar-dutt.com/#impedius"><img align="left" width="300" src="art/photos/impedius.webp" alt="Two 3D-printed buttons marked R and C, wired in a chain with crocodile clips."></a>

**[Impedius](https://www.bhaskar-dutt.com/#impedius)** · TEI 2025<br>Senses several resistance and capacitance values within a single circuit. Both buttons in the picture sit on the same two wires.

[Paper](https://doi.org/10.1145/3689050.3704949) · [Video](https://www.youtube.com/watch?v=aaT_SeJ6O8E) · [Toolkit](https://github.com/GraphiteD/Impedius-Toolkit)

<br clear="left">

<a href="https://www.bhaskar-dutt.com/#fedt"><img align="left" width="300" src="art/photos/fedt.webp" alt="A hand measuring small printed cubes with digital calipers."></a>

**[FEDT](https://www.bhaskar-dutt.com/#fedt)** · UIST 2025<br>An open tool with its own small language, for designing and running fabrication experiments in HCI. We used it to model 42 experiments from 10 papers.

[Paper](https://doi.org/10.1145/3746059.3747739) · [Video](https://www.youtube.com/watch?v=hNovD32BFOU) · [Code](https://github.com/valkyriesavage/FEDT)

<br clear="left">

<a href="https://www.bhaskar-dutt.com/#thesis"><img align="left" width="300" src="art/photos/thesis.webp" alt="A ceramic circuit board powering four green LEDs along its edge."></a>

**[Metal infused FDM clay 3D printing](https://www.bhaskar-dutt.com/#thesis)** · MSc thesis, 2025<br>Two ways to print porcelain and copper in one object with a single-nozzle clay printer. I used them to make a ceramic circuit board (in the picture), a heating pad, a touchpad and a bunny mug.

[Thesis](https://doi.org/10.5281/zenodo.21270339)

<br clear="left">

<a href="https://www.bhaskar-dutt.com/#kawach"><img align="left" width="300" src="art/photos/kawach.webp" alt="Four orange and black 3D-printed skins that turn a phone into desk objects: an hourglass, a clock, a forest and a stack of blocks."></a>

**[Kawach](https://www.bhaskar-dutt.com/#kawach)** · DIS 2024<br>Tangible skins that disguise a smartphone as an everyday object, so that it distracts less.

[Paper](https://doi.org/10.1145/3656156.3663696) · [Video](https://www.youtube.com/watch?v=iCtKYksBE7U)

<br clear="left">

<p align="center"><a href="https://www.bhaskar-dutt.com/#resrecon"><img width="134" src="art/pieces/rrmain.webp" alt="The main cube of ResRecon"></a> <a href="https://www.bhaskar-dutt.com/#resrecon"><img width="134" src="art/pieces/rrjoystick.webp" alt="The joystick module of ResRecon"></a> <a href="https://www.bhaskar-dutt.com/#captibles"><img width="134" src="art/pieces/globe.webp" alt="The globe of Captibles"></a> <a href="https://www.bhaskar-dutt.com/#captibles"><img width="134" src="art/pieces/catpen.webp" alt="The cat pen holder of Captibles"></a> <a href="https://www.bhaskar-dutt.com/#captibles"><img width="134" src="art/pieces/denture.webp" alt="The denture model of Captibles"></a> <a href="https://www.bhaskar-dutt.com/#captibles"><img width="134" src="art/pieces/house.webp" alt="The house of Captibles"></a></p>

**[ResRecon](https://www.bhaskar-dutt.com/#resrecon)** · 3D-printed input devices that can be rearranged, stacked and connected on regular touch screens. [Video](https://www.youtube.com/watch?v=wz3VBCJK4p4) · [Code](https://github.com/bhaskarsdose/Resrecon)

**[Captibles](https://www.bhaskar-dutt.com/#captibles)** · 3D-printed everyday objects that bring rich, tangible functionality to smartphones. [Video](https://www.youtube.com/watch?v=zxb4_EOf59Y) · [Repository](https://github.com/bhaskarsdose/Captibles)

**[pitARa](https://www.bhaskar-dutt.com/#pitara)** · a tangible toolkit that helps children of different ages with problem solving. One cube senses touch, motion and sound, and its skins turn it into a ball, a dinosaur or a spaceship.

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

PhD Community Award 2024, Department of Computer Science, University of Copenhagen. Reviewer for CHI, UIST, TEI, DIS and IMWUT. Student Volunteer Chair of SCF 2024. I also run, but I am definitely not fast :) My longest run so far is the Copenhagen Marathon in 2024.

<sub>The vase and the copper line are drawn by [two small Python scripts](https://github.com/bhaskarsdose/bhaskarsdose/tree/main/tools) in this repository.</sub>

<!--
How to change this page (this note is not shown):
- Words and links: edit them here and save. They are on your profile a minute later.
- The two sentences between the "contributions" and "repositories" marks, and the vase, are written by tools/vase.py every
  morning (Actions, "Print the vase"; the button "Run workflow" there does it at once).
- Pictures are in art/photos and art/pieces. The copper line is drawn by tools/materials.py.
- Keep each block with a picture inside a link on one single line, otherwise GitHub shows everyone the light version.
-->
