<p align="center">
  <picture>
    <img src="https://github.com/user-attachments/assets/bee8cf67-faa0-44f5-ad92-8c41b75d522b" alt="Freehand. Give the model a freehand!" width="240">
  </picture>
</p>

## Description

This is a VTOL being developed by my friend, **Hrishaan A**, and I, **Dhruv**. We are developing a bicopter from scratch for medicine delivery in rural areas, with our initial goal for this **V1** to reach a range of about **15 km**.

### Why we decided to design this

- Our grandparents reside in India, and in some Indian cities some parts of the roads can be quite unsafe due to a lack of street crossings. Currently, my grandparents have to cross a 2-way, 4-lane road with no traffic lights to buy medicines from a pharmacy. We don't want them to go through this anymore.
- But, even though options like taxi medicine delivery do exist for them, it doesn't exist for people in rural areas. Personally, my dad had to drive 25 min one way just to get essential medicines when we lived in the outskirts of a suburban area. That is even worse for people in rural areas, and we thought the air was the only option left.

### Introducing our VTOL

It carries around a **500 g – 1 kg payload**, controlled by a servo-powered bay, and has a fuselage for electronics and battery storage.

<p align="center">
  <img width="1439" height="760" alt="VTOL model" src="https://github.com/user-attachments/assets/60412bc3-d6c4-4d4d-a633-93c92b56276b" />
</p>

## Electronics Overview

| Component | Role |
| --- | --- |
| Flight controller | VTOL control |
| 2 × 3110 BLDC motors | Bicopter propulsion |
| MG996R servos | Tilt mechanism for VTOL transition |
| MG90S servo | Flap door at the bottom to hold and release the payload |
| MG90S servos | Ailerons, rudder and elevators |

## Bill of Materials

| Item | Supplier / link | Qty | Unit (CAD) | Total (CAD) |
| --- | --- | :---: | ---: | ---: |
| Flight controller (TBS Lucid H7 Wing) | [RotorVillage](https://rotorvillage.ca/tbs-lucid-h7-wing-flight-controller/) | 1 | $105.99 | $105.99 |
| Battery (GNB 6S 3500 mAh) | [RotorVillage](https://rotorvillage.ca/gnb-3500mah-6s-hv-70c-xt60/) | 1 | $94.00 | $94.00 |
| BLDC motors (GEPRC EM3110 900KV) | [RotorVillage](https://rotorvillage.ca/geprc-em3110-900kv-motor/?searchuuid=aa3afda4-ebac-43f4-98d3-61cfd8c2b24a&search_query=GEPRC+EM3110+900KV) | 2 | $37.28 | $74.56 |
| 65 A ESC | [AliExpress](https://www.aliexpress.com/item/1005009926106084.html) | 2 | $31.00 | $62.00 |
| 3 mm OD CF tube | [Great Hobbies](https://www.greathobbies.com/productinfo/?prod_id=TGHCT-05) | 1 | $7.00 | $7.00 |
| 6 mm OD CF tube | [Great Hobbies](https://www.greathobbies.com/productinfo/?prod_id=TGHCT-15) | 1 | $12.00 | $12.00 |
| 8 mm OD CF tube | [Great Hobbies](https://www.greathobbies.com/productinfo/?prod_id=TGHCT-26) | 6 | $10.00 | $60.00 |
| Filament (eSUN LW-PLA) | [Amazon.ca](https://www.amazon.ca/eSUN-Filament-Lightweight-Adhesion-Printers/dp/B0B9637CGH) | 1 | $49.00 | $49.00 |
| Control servos (MG90S), set of 10 | [Amazon.ca](https://www.amazon.ca/gp/product/B0CBZPD1SN) | 2 | $19.00 | $38.00 |
| GPS / compass module | [RotorVillage](https://rotorvillage.ca/mad-starnav-m10-k18-gps-compass/) | 1 | $17.00 | $17.00 |
| XT60 connectors (3 pairs) | [Amazon.ca](https://www.amazon.ca/dp/B07QH249CR) | 1 | $9.00 | $9.00 |
| 4 mm bullet connector pairs | [Amazon.ca](https://www.amazon.ca/dp/B096DWRP14) | 1 | $15.00 | $15.00 |
| 12 AWG wire, 2 m | [Amazon.ca](https://www.amazon.ca/dp/B0756TDTDM?th=1) | 1 | $16.00 | $16.00 |
| Props (Gemfan 1050, 1 CW + 1 CCW) | [RotorVillage](https://rotorvillage.ca/gemfan-1050-3-10-glass-fiber-nylon-prop-1cw-1ccw/) | 1 | $11.99 | $11.99 |
| Tilt servos (MG996R) | Already owned | 2 | $0.00 | $0.00 |
| **Total** | | | | **$571.54** |

> [!NOTE]
> I will buy components that exceed the max hardware grant possible out of pocket.
