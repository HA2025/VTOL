<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/pilldash_logo_dark.svg">
    <img src="assets/pilldash_logo.svg" alt="PillDash: medicine delivery by air" width="520">
  </picture>
</p>

<p align="center">
  <b>A home-built bicopter tilt-rotor VTOL for medicine delivery in rural areas.</b>
</p>

<p align="center">
  <img alt="Stage: V1" src="https://img.shields.io/badge/stage-V1-2A8C82">
  <img alt="Range goal: 15 km" src="https://img.shields.io/badge/range_goal-15_km-16232E">
  <img alt="Payload: 500 g to 1 kg" src="https://img.shields.io/badge/payload-500_g_–_1_kg-16232E">
  <img alt="Conrad Challenge" src="https://img.shields.io/badge/Conrad_Challenge-due_Jan_7-5B6872">
</p>

<p align="center">
  <a href="#description">Description</a> ·
  <a href="#electronics-overview">Electronics</a> ·
  <a href="#bom">BOM</a> ·
  <a href="#vtol-software">Software</a> ·
  <a href="https://cad.onshape.com/documents/d1bab82416507e40e09a1f66/w/143f86dcc01e88f9e65b58f7/e/c1c2eaad2790bc4db2ba6b87?renderMode=0&uiState=6b1a33a3809600ee1e9daa4b">Final CAD ↗</a>
</p>

---

## Description

This is a VTOL being developed by my friend, **Hrishaan A** (iStillKidYouNot on Slack), and I, **Dhruv** (Ryo Yamada on Slack). We are developing a bicopter from scratch for medicine delivery in rural areas, with our initial goal for this **V1** to reach a range of about **15 km**. 
Hrishaan and I will ship seperately, with Hrishaan shipping his code time and I shipping the time I spent on design.

> [!NOTE]
> **AI usage disclosure**
>
> AI was used to generate the render, especially Claude. AI was used to do some of the math and review the design, though most of it was done by hand with engineer assistance and CAD review from a lot of cool people on Slack!! (see here: [Google Doc](https://docs.google.com/document/d/14mrB6WzamTQAp5JIcEkkA4iScY2xUioR7-GW9KWKVtQ/edit?usp=sharing)) Code ideas were also generated with AI help. I also used Claude to make me the logo for this readme/our company.

### Why we decided to design this

- Even though services like taxi medicine delivery do exist for older people who need medicines in urban areas, it doesn't exist for people in rural areas. Personally, my dad had to drive 25 min one way just to get essential medicines when we lived in the outskirts of a suburban area. That is even worse for people in rural areas, and we thought the air was the only option left.
- This project is being designed for the **Conrad Challenge**, an entrepreneurial-innovation competition for high school students. The deadline is **Jan 7th**.

### Introducing our VTOL

It carries around a **500 g – 1 kg payload**, controlled by a servo-powered bay, and has a fuselage for electronics and battery storage. It is a bicopter, as I said before, fully designed from scratch made for 3D printing. It will also have a 250g ballast at the front of the fuselage to ensure balance and a safe, flyable state with a good CG.

<p align="center">
  <img width="1439" height="760" alt="Render of the PillDash bicopter VTOL" src="https://github.com/user-attachments/assets/43fa9629-7f1b-4195-b2d0-1205a2cb05a7" />
</p>

<img width="2255" height="1335" alt="image" src="https://github.com/user-attachments/assets/968d2d58-f55a-40a0-a622-1001dda60c4c" />

<p align="center">
  <a href="https://cad.onshape.com/documents/d1bab82416507e40e09a1f66/w/143f86dcc01e88f9e65b58f7/e/c1c2eaad2790bc4db2ba6b87?renderMode=0&uiState=6b1a33a3809600ee1e9daa4b"><b>Open the final CAD in Onshape ↗</b></a>
</p>


## Aero Analysis
Using XFLR5, I simulated the aerodynamics of the VTOL, including the state of it with the payload, and the state afterward the payload is dropped. The static margin is about 7% with no payload, and 16% with a payload, both of which are controllable and safe to fly, even though the latter is a bit nose-heavy. A ballast had to be added to achieve this.
Here are some cool screenshots!!

### Without Payload
<img width="1552" height="1066" alt="Screenshot 2026-12-15 at 4 58 41 PM" src="https://github.com/user-attachments/assets/d73bf443-9a86-4cbc-8caf-30b4140d6d86" />

### With Payload
<img width="1552" height="1066" alt="Screenshot 2026-12-15 at 4 57 54 PM" src="https://github.com/user-attachments/assets/841e0b57-ae43-4d48-b958-4392cb4e1f49" />

### Mass Overview
<img width="1552" height="1066" alt="Screenshot 2026-12-15 at 5 28 01 PM" src="https://github.com/user-attachments/assets/2d321279-daef-4dbf-9ad9-bcaf4c11d938" />
XFLR5 file is attached to repo if u would like to take a look.

---
## Electronics Overview

| Component | Role |
| --- | --- |
| Flight controller | VTOL control |
| 2 × 3110 BLDC motors | Bicopter propulsion |
| MG996R servos | Tilt mechanism for VTOL transition |
| MG90S servo | Flap door at the bottom to hold and release the payload |
| MG90S servos | Ailerons, rudder and elevators |

---

## BOM

| Item | Supplier / link | Qty | Unit (CAD) | Total (CAD) |
| --- | --- | --- | --- | --- |
| Flight controller (TBS Lucid H7 Wing) | [RotorVillage item](https://rotorvillage.ca/tbs-lucid-h7-wing-flight-controller/) | 1 | $105.99 | $105.99 |
| Battery (GNB 6S 2300 mAh 60C) | [RotorVillage item](https://rotorvillage.ca/gnb-2300mah-6s-60c-lipo-xt60/) | 1 | $50.99 | $50.99 |
| BLDC motors (GEPRC EM3110 900KV) | [RotorVillage item](https://rotorvillage.ca/geprc-em3110-900kv-motor/) | 2 | $37.28 | $74.56 |
| 65 A ESC | [AliExpress item](https://www.aliexpress.com/item/1005009926106084.html) | 2 | $31.00 | $62.00 |
| 3 mm OD CF tube | [Great Hobbies](https://www.greathobbies.com/productinfo/?prod_id=TGHCT-05) | 1 | $7.00 | $7.00 |
| 6 mm OD CF tube | [Great Hobbies](https://www.greathobbies.com/productinfo/?prod_id=TGHCT-15) | 1 | $12.00 | $12.00 |
| 8 mm OD CF tube | [Great Hobbies](https://www.greathobbies.com/productinfo/?prod_id=TGHCT-26) | 6 | $10.00 | $60.00 |
| Filament (eSUN LW-PLA) | [Amazon.ca item](https://www.amazon.ca/eSUN-Filament-Lightweight-Adhesion-Printers/dp/B0B9637CGH) | 1 | $49.00 | $49.00 |
| Control servos (MG90S), set of 10 | [Amazon.ca item](https://www.amazon.ca/gp/product/B0CBZPD1SN) | 1 | $19.00 | $19.00 |
| GPS / compass module | [RotorVillage item](https://rotorvillage.ca/mad-starnav-m10-k18-gps-compass/) | 1 | $17.00 | $17.00 |
| Pi camera (Podazz Pi Zero, OV5647 5 MP) | [Amazon.ca item](https://www.amazon.ca/dp/B0DG5GKQ7Y) | 1 | $11.00 | $11.00 |
| Adjustable turnbuckles (MECCANIXITY) | [Amazon.ca item](https://www.amazon.ca/dp/B0GCJQWNN2?th=1) | 2 | $10.00 | $20.00 |
| Adjustable turnbuckles (MECCANIXITY), second size | [Amazon.ca item](https://www.amazon.ca/dp/B0GCJ89B36?th=1) | 1 | $12.00 | $12.00 |
| XT60 connectors (3 pairs) | [Amazon.ca item](https://www.amazon.ca/dp/B07QH249CR) | 1 | $9.00 | $9.00 |
| 4 mm bullet connector pairs | [Amazon.ca item](https://www.amazon.ca/dp/B096DWRP14) | 1 | $15.00 | $15.00 |
| 12 AWG wire, 2 m | [Amazon.ca item](https://www.amazon.ca/dp/B0756TDTDM?th=1) | 1 | $16.00 | $16.00 |
| Props (Gemfan 1050, 1 CW + 1 CCW) | [RotorVillage item](https://rotorvillage.ca/gemfan-1050-3-10-glass-fiber-nylon-prop-1cw-1ccw/) | 1 | $11.99 | $11.99 |
| Tilt servos (MG996R) | Already owned | 2 | $0.00 | $0.00 |
| MG90S | Some Already owned | 3 | $0.00 | $0.00
| **Canadian Dollars Total** |  |  |  | **$552.53** |
| **US Dollars Total**| | | | **$398** |


> [!NOTE]
> I will buy components that exceed the max hardware grant possible out of pocket.

---

## VTOL Software

This VTOL runs on a **Raspberry Pi 5**, as well as a **YOLOv8** computer vision model that detects obstacles (that is currently something that we plan to refine after the build is complete).

### MAVLink Programme: `mavlink_bridge.py`

This program is basically a program that connects the Raspberry Pi 5 to the flight controller over **UART at 115200 baud**. Some of the key parameters within the telemetry include:

| Parameter | Type | Description |
| --- | --- | --- |
| `altitude` | float | The relative height above home in meters |
| `lat`, `long` | float | The GPS latitude and longitude of the aircraft |
| `roll`, `pitch`, `yaw` (degrees) | float | The orientation angles in degrees, converted from radians |
| `armed` | Boolean | Returns whether the aircraft is armed or not |
| `mode` | – | Contains the flight behavior such as `AUTO`, `QHOVER`, etc. |

#### What it does overall

This programme connects to the FC and waits up to 10 seconds to obtain a "heartbeat" signal that tells the companion computer of the status of the FC, which, if this check is passed, broadcasts sensor data four times per second. The Pi then takes this in and converts into readable units, while checking if the motors are armed. It then subsequently releases the payload once it is confirmed that the drop area is safe (based on results from the WIP `obstacle_detection.py`). It then runs a test loop in the terminal that broadcasts all the live data until it is stopped.

### AI Model

We are using a **YOLOv8 Nano** that is exported to an **ONNX** file.

### The Obstacle Detection Programme

- Implemented using **OpenCV** and **Ultralytics**.
- It evaluates the "Goldilocks' Zone" for the landing region for the payload using a variety of hazardous classes such as persons, bicycles, cars, motorcycles, buses, trucks, cats, and dogs that would be dangerous to offload on them.
