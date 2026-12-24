- `snow.jpg`: visitor's flash snapshot (Canon PowerShot A710 IS, 19 Dec 2009, Panoramio) https://commons.wikimedia.org/wiki/File:College_Walk_in_the_snow_at_Columbia_University_-_panoramio.jpg
- `bust.npz`: shaded head and shoulders on a lattice, for the graph layout

## Handover for s7_1 / s7_2 (from the graph agent)
- s7_2.py had a good full take at out/s7_2-014925-22328 (real chkdsk of a really broken NTFS disk, then the recovered photo).
- The VM run for s7_1 (scenes/s7_vm.py on Linux: real bugcheck, autochk, SOS boot, automatic repair) is GitHub run 51607749687, workflow f_vm, artifact "out", done about 02:20: `gh run download 51607749687 -R s1dny/screenlife-mv -n out`. s7_1.py plays frames listed in assets/s7/vm/cut.json = [[song time, png], ...], which nobody has written yet.
