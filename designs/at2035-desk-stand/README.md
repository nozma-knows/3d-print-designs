[← All designs](../)

# Compact desk stand for the Audio-Technica AT2035

After my previous stand broke, I wanted a stronger post that still fit on a small desk. The post and base print as one piece, with a separate locking nut on the same plate.

The original shock mount holds the mic and sets its tilt. The nut lets you point the mount over the foot without leaving the threads loose. No added screws, inserts, glue or ballast.

**[Download the P1S project](https://github.com/nozma-knows/3d-print-designs/releases/download/at2035-v1.0.0/AT2035-190mm-254g-P1S.3mf)** · [Complete stand ZIP](https://github.com/nozma-knows/3d-print-designs/releases/download/at2035-v1.0.0/AT2035-desk-stand-v1.0.0.zip) · [Stand STL](print/Stand-190mm.stl) · [Nut STL](print/Locknut.stl)

<img src="images/AT2035-front.png" width="32%" alt="Front view with the microphone tilted back"> <img src="images/AT2035-angle.png" width="32%" alt="Three-quarter view showing the hinge and XLR connector"> <img src="images/AT2035-side.png" width="32%" alt="Side view showing clearance between the cable and post">

*The AT2035 in its original shock mount, photographed from three angles. I removed the backgrounds with hand-traced masks. I printed and used this version. I haven’t measured its breaking strength or long-term durability.*

You can also find this design on [Printables](https://www.printables.com/model/1981261-at2035-compact-desk-stand-no-hardware-or-supports) · [Thingiverse](https://www.thingiverse.com/thing:7460781)

## Check the mount before printing

The stand has a **5/8″-27** stud. [Audio-Technica lists a 3/8″-16 reducer with the AT2035](https://docs.audio-technica.com/us/at2035_submit.pdf#page=2). If the socket looks much smaller than the stud, check for that insert first.

With the mic out, look for a separate metal ring with two opposing slots. Hold the solid part of the mount, fit a coin across both slots and turn the ring counterclockwise as you look into the socket. Keep the reducer for other stands. If you can’t identify a removable ring or it resists, stop and check the mount. [Photo guide to the reducer](https://www.sweetwater.com/sweetcare/articles/my-mic-clipshock-mount-doesnt-fit-on-my-mic-stand/).

The foot occupies **84 × 112 mm**. Allow **141 mm** of depth for the rear brace. Height is **190 mm** including the 17.5 mm stud. The 8 mm nut leaves up to 9.5 mm for the mount.

## Print

<img src="images/Stand.png" width="46%" alt="Assembled stand with the locknut seated below the stud"> <img src="images/As-printed.png" width="46%" alt="Separate upright stand and locknut in print orientation">

*Renders of the stand with the locking nut installed and the two parts as they sit on the plate.*

Open [the 3MF](print/AT2035-190mm-254g-P1S.3mf) as a project in Bambu Studio to keep the height ranges and nut settings. Select your actual plate and filament, then slice and preview both parts. The P1S estimate with a 0.4 mm nozzle is **254 g of PETG and 9 h 24 min**.

For another slicer, import both STLs in millimeters. Keep the stand upright and the nut flat. Print by layer at **100% scale** with supports off. Scaling changes the thread diameter and pitch.

| Region | Layer height | Walls | Infill |
| --- | --- | --- | --- |
| Foot, 0–8.2 mm | 0.20 mm first layer, then 0.08 mm | 6 | 35% cubic |
| Foot, 8.2–26 mm | 0.20 mm | 6 | 35% cubic |
| Post, 26–166 mm | 0.20 mm | 6 | 20% cubic |
| Upper post and stud, 166–190 mm | 0.08 mm | 18 | 25% gyroid |
| Locking nut | 0.20 mm first layer, then 0.08 mm | 8 | 45% gyroid |

Both parts start with fine layers so the nut can print alongside the foot. Let the plate cool before removing either part.

## Assemble

<img src="images/Thread-detail.png" width="440" alt="Close-up render of the exposed stud and ridged finger-tight locking nut">

1. Set the entire foot on a flat desk, with the post at the back and the long end of the foot toward you.
2. Looking down from the tip of the stud, turn the printed nut clockwise until it reaches the shoulder. Screw the empty shock mount on by hand until it meets the nut. Stop if it binds, skips or bottoms out.
3. Back the mount off less than one turn to center the mic over the foot. Hold the mount there and finger-tighten the nut counterclockwise up against it.
4. Support the mic while fitting it into the suspension. Aim the logo toward your mouth and adjust the hinge. Leave a slack loop in the XLR cable so the plug clears the brace and the cable doesn’t pull on the stand.

Check for rocking, slipping or cracks before letting go. Keep the stand away from desk edges. A sideways bump or a taut cable can tip the compact base.

## Source

The [Python generator](source/stand.py) builds both STLs in millimeters. With Python 3.11 in a virtual environment, run these commands from the design folder.

```sh
python -m pip install -r source/requirements.txt
python source/stand.py
```

Outputs go to `source/build/`. The Bambu Studio project contains additional slicer settings and must be updated separately if the geometry changes.

## Model license

[AT2035 desk stand by nozma-knows](https://github.com/nozma-knows/3d-print-designs/tree/main/designs/at2035-desk-stand) · [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)

You can share and remix the printable models for noncommercial purposes with credit. Link to the design and license and indicate any changes. This license applies only to the original models in the STL and 3MF files. No license is granted here for the Python source. This is an independent design.
